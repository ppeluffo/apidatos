#!/home/pablo/Spymovil/python/proyectos/APICOMMS_2025/.venv/bin/python

from flask_restful import Resource, reqparse
from dependency_injector.wiring import inject, Provide
from container import Container
from servicios.usuarioservice import UsuarioService


class UsuarioResource(Resource):

    @inject
    def __init__(self, service: UsuarioService = Provide[Container.usuario_service], logger = Provide[Container.logger]):
        self.usuario_service = service
        self.logger = logger
        
    def get(self):
        '''
        Retorna para un usuario dado los datos propios
        '''
        self.logger.debug("")

        parser = reqparse.RequestParser()
        parser.add_argument('user',type=str,location='args',required=True)
        args=parser.parse_args()
        user = args['user']

        d_rsp = self.usuario_service.read_user_configuration(user)
        status_code = d_rsp.pop('status_code', 500)

        # No mando detalles de los errores en respuestas x seguridad.
        if status_code == 502:
            _ = d_rsp.pop('msg', '')
            d_rsp['msg'] = "SERVICIO NO DISPONIBLE TEMPORALMENTE"
        return d_rsp, status_code
    
    def post(self):
        '''
        Creamos un usuario nuevo.
        '''
        self.logger.debug("")
 
        parser = reqparse.RequestParser()
        parser.add_argument('label',type=str,location='json',required=True)
        args=parser.parse_args()
        label = args['label']

        d_rsp = self.usuario_service.create_new_user(label)
        status_code = d_rsp.pop('status_code', 500)

        # No mando detalles de los errores en respuestas x seguridad.
        if status_code == 502:
            _ = d_rsp.pop('msg', '')
            d_rsp['msg'] = "SERVICIO NO DISPONIBLE TEMPORALMENTE"
        return d_rsp, status_code
    

    def delete(self):
        """
        """
        self.logger.debug("")
 
        parser = reqparse.RequestParser()
        parser.add_argument('user',type=str,location='args',required=True)
        args=parser.parse_args()
        user_id = args['user']

        d_rsp = self.usuario_service.delete_user(user_id)
        status_code = d_rsp.pop('status_code', 500)

        # No mando detalles de los errores en respuestas x seguridad.
        if status_code == 502:
            _ = d_rsp.pop('msg', '')
            d_rsp['msg'] = "SERVICIO NO DISPONIBLE TEMPORALMENTE"
        return d_rsp, status_code

