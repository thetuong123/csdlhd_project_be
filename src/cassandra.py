from cassandra.cluster import Cluster
from cassandra.cqlengine import connection
from cassandra.query import dict_factory
def connect_to_cassandra():
    cluster = Cluster(["127.0.0.1"], port=9042)
    session = cluster.connect("qtcsdlhd")
    session.row_factory = dict_factory 
    connection.set_session(session) 
    return session
