#!/home/pablo/Spymovil/python/proyectos/APICOMMS_2025/.venv/bin/python

from datasources.pgsql.models import Usuarios

class EquipoService:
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

        d_res =  self.repo.read_configuracion_equipos()

        #self.logger.debug(f"d_res={d_res}")

        if d_res.get('rsp','ERR') == 'OK':
            l_equipos = []
            for conf in d_res['configuraciones']:
                unit_id = conf.unit_id
                uid = conf.uid
                jconfig = conf.jconfig
                l_equipos.append( {'unit':unit_id, 'uid': uid, 'jconfig': jconfig })
            d_res = {'rsp':'OK', 'l_equipos': l_equipos }

        return d_res
