#!/home/pablo/Spymovil/python/proyectos/APICOMMS_2025/.venv/bin/python
"""
API REST para acceder a los servicios de REDIS del servidor de comunicaciones

"""

import logging
from config import settings

from resources import helpresource
from resources import pingresource

from resources import listarusuariosresource
from resources import listarequiposresource
from resources import usuarioresource
from resources import datosresource

from container import Container

from flask import Flask
from flask_restful import Api

from utilidades.login_config import configure_logger

def create_app(gunicorn: bool = False):

    app = Flask(__name__)
    api = Api(app)

    container = Container()

    # Sobrescribir logger según modo
    container.logger.override(configure_logger("api-datos", gunicorn=gunicorn))
    container.init_resources()
    container.wire(modules=[__name__])


    api.add_resource( pingresource.PingResource, '/apidatos/ping')
    api.add_resource( helpresource.HelpResource, '/apidatos/help')
    api.add_resource( usuarioresource.UsuarioResource, '/apidatos/usuarios')
    api.add_resource( listarusuariosresource.ListarUsuariosResource, '/apidatos/config/usuarios')
    api.add_resource( listarequiposresource.ListarEquiposResource, '/apidatos/config/equipos')
    api.add_resource( datosresource.DataResource, '/apidatos/datos')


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

