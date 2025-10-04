#!/home/pablo/Spymovil/python/proyectos/APICOMMS_2025/.venv/bin/python

from flask_restful import Resource, reqparse
from dependency_injector.wiring import inject, Provide
from container import Container

class HelpResource(Resource):

    @inject
    def __init__(self, logger = Provide[Container.logger]):
        self.logger = logger

    def get(self):
        ''' Retorna la descripcion de los metodos disponibles
        '''
        self.logger.debug("")
        
        d_options = {
            'GET /apidatos/ping':'Prueba las respuesta y conexión a Pgsql',
            'POST /apidatos/usuarios':'Crea un nuevo usuario y retorna su id',
            'GET /apidatos/usuarios?user=USER':'Devuelve los datos del usuario',
            'DELETE /apidatos/usuarios?user=USER':'Borra el usuario',
            'GET /apidatos/datos?user=USER':'Pide un chunk de datos.',
        }
        
        return {'rsp': 'OK', 'd_options': d_options} , 200