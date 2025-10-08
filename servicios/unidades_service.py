#!/home/pablo/Spymovil/python/proyectos/APICOMMS_2025/.venv/bin/python

class UnidadesService:
    """
    """
    def __init__(self, repositorio, logger):
        self.repo = repositorio
        self.logger = logger


    def listar_configuracion_equipos(self):
        """
        Generamos 2 listas: de plc y de dataloggers
        """
        self.logger.debug("")
        
        d_rsp = self.repo.listar_configuracion_plcs()
        l_plcs = []        
        if d_rsp.get('status_code',0) == 200:
            plcs_raw = d_rsp['plcs_raw']
            l_plcs = [ element.unit_id for element in plcs_raw]
        else:
            return d_rsp

        d_rsp = self.repo.listar_configuracion_dlgs()
        l_dlgs = []        
        if d_rsp.get('status_code',0) == 200:
            dlgs_raw = d_rsp['dlgs_raw']
            l_dlgs = [ element.unit_id for element in dlgs_raw]
            d_rsp = { 'status_code':200, 
                     'nro_plcs': len(l_plcs), 'l_plcs': l_plcs,
                     'nro_dlgs': len(l_dlgs), 'l_dlgs': l_dlgs
                     }

        return d_rsp
    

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
