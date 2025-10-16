import json
import traceback
from datetime import date

from sqlalchemy import and_, extract, cast, Integer
from sqlalchemy.orm import Session

from src.models import Route, Schedule
from src.redis import RedisClient

r = RedisClient()


async def store_in_redis(key: str, value: str) -> None:
    await r.set_key(key, value)


async def find_in_redis(key: str) -> str:
    result = await r.get_key(key)
    return result


async def service_read_all(db: Session):
    result = (
        db.query(
            Route.id,
            Route.departure,
            Route.arrival,
            cast(extract("epoch", Schedule.departure_time), Integer).label(
                "departure_time"
            ),
            cast(extract("epoch", Schedule.arrival_time), Integer).label(
                "arrival_time"
            ),
        )
        .join(Schedule, Route.id == Schedule.route_id, isouter=True)
        .order_by(Schedule.departure_time)
        .all()
    )

    response = [row._asdict() for row in result]

    return response


def generate_key(departure: str, arrival: str, departure_time: date) -> str:
    departure = departure.replace(" ", "")
    arrival = arrival.replace(" ", "")
    departure_time = departure_time.strftime("%Y-%m-%d")
    return f"{departure}-{arrival}-{departure_time}"


async def find_bus_service(
    departure: str,
    arrival: str,
    departure_time: date,
    db: Session,
):
    try:
        # Generate a key for Redis
        key = generate_key(departure, arrival, departure_time)

        print(f"Key: {key}")
        # Check if the key exists in Redis
        data_in_redis = await find_in_redis(key)

        if data_in_redis:
            print("Fetching data from Redis")
            return json.loads(data_in_redis)
        else:
            print("Querying the database")
            # Query the postgres database
            result = (
                db.query(
                    Route.id,
                    Route.departure,
                    Route.arrival,
                    cast(extract("epoch", Schedule.departure_time), Integer).label(
                        "departure_time"
                    ),
                    cast(extract("epoch", Schedule.arrival_time), Integer).label(
                        "arrival_time"
                    ),
                )
                .join(Schedule, Route.id == Schedule.route_id)
                .filter(
                    and_(
                        Route.departure == departure,
                        Route.arrival == arrival,
                        Route.departure_time == departure_time,
                    )
                )
                .order_by(Schedule.departure_time)
                .all()
            )

            # Convert the result set into a list of dictionaries
            response = [row._asdict() for row in result]

            # Convert the list of dictionaries into a JSON string
            value = json.dumps(response)

            # Store the JSON string in Redis
            await store_in_redis(key, value)

            return response
    except Exception:
        traceback.print_exc()
