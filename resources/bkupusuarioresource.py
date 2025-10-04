#!/home/pablo/Spymovil/python/proyectos/APICOMMS_2025/.venv/bin/python

from flask_restful import Resource, reqparse
from dependency_injector.wiring import inject, Provide
from container import Container
from servicios.usuarioservice import UsuarioService

class BkupUsuarioResource(Resource):

    @inject
    def __init__(self, service: UsuarioService = Provide[Container.usuario_service], logger = Provide[Container.logger]):
        self.usuario_service = service
        self.logger = logger
        
    def get(self):
        """
        Lectura de todos los usuarios de la BD
        Implementa el acceso a todos los datos de usuarios.
        Es con el fin de manejar el respaldo de estos.
        """
        self.logger.debug(f"")

        d_res = self.usuario_service.read_usuarios()
        
        return d_res, 200


