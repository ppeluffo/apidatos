#!/home/pablo/Spymovil/python/proyectos/APICOMMS_2025/.venv/bin/python

from dependency_injector import containers, providers
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from servicios.pingservice import PingService
from servicios.usuarioservice import UsuarioService
from servicios.equiposservice import EquiposService
from servicios.datosservice import DatosService

from repositorios.repopgsql import RepoPgsql

from datasources.pgsql.bdapi import ApiBdPgsql

from utilidades.login_config import configure_logger

from config import settings

class Container(containers.DeclarativeContainer):
    
    wiring_config = containers.WiringConfiguration(
        modules=["resources.pingresource",
                 "resources.helpresource",
                 "resources.listarusuariosresource",
                 "resources.listarequiposresource",
                 "resources.usuarioresource",
                 "resources.datosresource"
                 ]
    )
    
    # Logger (singleton compartido)
    logger = providers.Singleton(configure_logger, name="api-redis")

    # Engine y session factory BDLOCAL
    engine_pgsql = providers.Singleton(
        create_engine,
        url=settings.PGSQL_URL, 
        echo=False, 
        isolation_level="AUTOCOMMIT", 
        connect_args={'connect_timeout': 5}
    )

    session_pgsql = providers.Singleton(
        sessionmaker,
        bind = engine_pgsql
    )
    
    # Datasources
    ds_pgsql = providers.Factory( ApiBdPgsql, session_factory = session_pgsql, logger=logger )
    
    # Repositorios
    repo = providers.Factory(RepoPgsql,datasource=ds_pgsql, logger=logger)
    
    # Servicios
    ping_service = providers.Factory(PingService, repositorio=repo, logger=logger)
    usuario_service = providers.Factory(UsuarioService, repositorio=repo, logger=logger)
    equipo_service = providers.Factory(EquiposService, repositorio=repo, logger=logger)
    data_service = providers.Factory(DatosService, repositorio=repo, logger=logger)

    


