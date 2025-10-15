#!/home/pablo/Spymovil/python/proyectos/APICOMMS_2025/.venv/bin/python


from dependency_injector import containers, providers
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from servicios.ping_service import PingService
from servicios.usuarios_service import UsuariosService
from servicios.unidades_service import UnidadesService
from servicios.uid2id_service import Uid2idService
from servicios.config_service import ConfigService
from servicios.datos_service import DatosService
from servicios.housekeeping_service import HouseKeepingService
from servicios.loglevel_service import LogLevelService

from repositorios.repodatos import RepoDatos

from datasources.pqsql.apibdpgsql import ApiBdPgsql

from utilidades.login_config import configure_logger

from config import settings

class Container(containers.DeclarativeContainer):
    
    wiring_config = containers.WiringConfiguration(
        modules=["resources.ping_resource",
                 "resources.help_resource",
                 "resources.usuarios_resource",
                 "resources.listarusuarios_resource",
                 "resources.listarunidades_resource",
                 "resources.uid2id_resource",
                 "resources.config_resource",
                 "resources.datos_resource",
                 "resources.insertdatosbulk_resource",
                 "resources.housekeeping_resource",
                 "resources.loglevel_resource",

                 ]
    )
    
    # Logger (singleton compartido)
    logger = providers.Singleton(configure_logger, name="api-datos")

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
    repo = providers.Factory(RepoDatos,datasource=ds_pgsql, logger=logger)
    
    # Servicios
    ping_service = providers.Factory(PingService, repositorio=repo, logger=logger)
    usuarios_service = providers.Factory(UsuariosService, repositorio=repo, logger=logger)
    unidades_service = providers.Factory(UnidadesService, repositorio=repo, logger=logger)
    uid2id_service = providers.Factory(Uid2idService, repositorio=repo, logger=logger)
    config_service = providers.Factory(ConfigService, repositorio=repo, logger=logger)
    datos_service = providers.Factory(DatosService, repositorio=repo, logger=logger)
    housekeeping_service = providers.Factory(HouseKeepingService, repositorio=repo, logger=logger)
    loglevel_service = providers.Factory(LogLevelService, logger=logger)




