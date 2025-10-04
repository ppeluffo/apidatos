#!/home/pablo/Spymovil/python/proyectos/APICOMMS_2025/.venv/bin/python

from flask_restful import Resource, reqparse
from dependency_injector.wiring import inject, Provide
from container import Container
from servicios.dataservice import DataService

class DataResource(Resource):

    @inject
    def __init__(self, service: DataService = Provide[Container.data_service], logger = Provide[Container.logger]):
        self.data_service = service
        self.logger = logger
        
    def get(self):
        """
        Pide datos.
        Se entrega un chunk de datos y se marca en la tabla de usuarios
        """
        self.logger.debug("")

        parser = reqparse.RequestParser()
        parser.add_argument('user',type=str,location='args',required=True)
        args=parser.parse_args()
        user_id = args['user']
        
        d_rsp = self.data_service.read_data_chunk(user_id)

        return d_rsp,200


