#!/home/pablo/Spymovil/python/proyectos/APICOMMS_2025/.venv/bin/python

from datasources.pgsql.models import Usuarios

class EquiposService:
    """
    """
    def __init__(self, repositorio, logger):
        self.repo = repositorio
        self.logger = logger

    def read_configuracion_equipos(self):
        """
        Lee todos los usuarios de la BD
        """
        self.logger.debug("")

        d_rsp =  self.repo.read_configuracion_equipos()

        if d_rsp.get('status_code',0) == 200:
            l_equipos = []
            for conf in d_rsp['configuraciones']:
                unit_id = conf.unit_id
                uid = conf.uid
                jconfig = conf.jconfig
                l_equipos.append( {'unit':unit_id, 'uid': uid, 'jconfig': jconfig })
            d_rsp = {'status_code': 200, 'l_equipos': l_equipos }

        return d_rsp
