#!/home/pablo/Spymovil/python/proyectos/APICOMMS_2025/.venv/bin/python


from config import settings

class HouseKeepingService:
    """
    Las tareas de housekeeping son aquellas de mantenimiento de la base de datos PGSQL.
    En principio solo implementamos limitar el tamaño de la tabla online.
    """
    def __init__(self, repositorio, logger):
        self.repo = repositorio
        self.logger = logger

    def do_housekeeping(self):
        """
        """
        self.logger.debug("")
        
        d_rsp = self.repo.leer_data_ptr_usuarios_activos(settings.MAX_HOURS_BACK_HOUSEKEEPING)

        if d_rsp.get('status_code',0) == 200:
            # La BD devuelve una lista de tuplas !!
            #  D_RSP={'status_code': 200, 'data': [(3724679918,), (3724679918,), (3724682615,), (3724682615,), (3724682615,),..]
            data = d_rsp['data']
            l_ptrs = [ x[0] for x in data ]
            min_ptr = min(l_ptrs)
            self.logger.debug(f"min_ptr={min_ptr}")

            d_rsp = self.repo.achicar_tb_online(min_ptr)

        return d_rsp
    
