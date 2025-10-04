#!/home/pablo/Spymovil/python/proyectos/APICOMMS_2025/.venv/bin/python

from flask_restful import Resource, reqparse
from dependency_injector.wiring import inject, Provide
from container import Container
from servicios.equiposervice import EquipoService

class BkupEquipoResource(Resource):

    @inject
    def __init__(self, service: EquipoService = Provide[Container.equipo_service], logger = Provide[Container.logger]):
        self.equipo_service = service
        self.logger = logger
        
    def get(self):
        """
        Lectura de todos los usuarios de la BD
        Implementa el acceso a todos los datos de usuarios.
        Es con el fin de manejar el respaldo de estos.
        """
        self.logger.debug(f"")

        d_res = self.equipo_service.read_configuracion_equipos()
        
        return d_res, 200


