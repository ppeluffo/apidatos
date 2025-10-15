#!/home/pablo/Spymovil/python/proyectos/APICOMMS_2025/.venv/bin/python
"""
API REST para acceder a los servicios de REDIS del servidor de comunicaciones

"""

import logging
from config import settings
from flask import Flask
from flask_restful import Api


from resources import help_resource
from resources import ping_resource

from resources import usuarios_resource
from resources import listarusuarios_resource
from resources import listarunidades_resource
from resources import uid2id_resource
from resources import config_resource
from resources import datos_resource
from resources import insertdatosbulk_resource
from resources import housekeeping_resource
from resources import loglevel_resource

from container import Container

from utilidades.login_config import configure_logger


def create_app(gunicorn: bool = False):

    app = Flask(__name__)
    api = Api(app)

    container = Container()

    # Sobrescribir logger según modo
    container.logger.override(configure_logger("api-datos", gunicorn=gunicorn))
    container.init_resources()
    container.wire(modules=[__name__])

    api.add_resource( ping_resource.PingResource, '/apidatos/ping')
    api.add_resource( help_resource.HelpResource, '/apidatos/help')
    api.add_resource( usuarios_resource.UsuarioResource, '/apidatos/usuarios')
    api.add_resource( listarusuarios_resource.ListarUsuariosResource, '/apidatos/listarusuarios')
    api.add_resource( listarunidades_resource.ListarUnidadesResource, '/apidatos/listarunidades')
    api.add_resource( uid2id_resource.Uid2idResource, '/apidatos/uid2id')
    api.add_resource( config_resource.ConfigResource, '/apidatos/config')
    api.add_resource( datos_resource.DatosResource, '/apidatos/datos')
    api.add_resource( insertdatosbulk_resource.InsertDatosBulkResource, '/apidatos/insertdatosbulk')
    api.add_resource( housekeeping_resource.HouseKeepingResource, '/apidatos/housekeeping')
    api.add_resource( loglevel_resource.LogLevelResource, '/apidatos/loglevel')
    
    return app

# Lineas para cuando corre en gurnicorn
if __name__ != '__main__':
    gunicorn_logger = logging.getLogger('gunicorn.error')
    app = create_app(gunicorn=True)
    app.logger.handlers = gunicorn_logger.handlers
    app.logger.setLevel(gunicorn_logger.level)
    app.logger.info(f'Starting APIDATOS: PGSQL_HOST={settings.PGSQL_HOST}, PGSQL_PORT={settings.PGSQL_PORT}')


# Lineas para cuando corre en modo independiente
if __name__ == '__main__':
    app = create_app(gunicorn=False)
    app.run(host='0.0.0.0', port=5300, debug=True)


