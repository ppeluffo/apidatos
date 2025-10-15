#!/home/pablo/Spymovil/python/proyectos/APICOMMS_2025/.venv/bin/python

from flask_restful import Resource, reqparse
from dependency_injector.wiring import inject, Provide
from container import Container
from servicios.unidades_service import UnidadesService

class ListarUnidadesResource(Resource):

    @inject
    def __init__(self, service: UnidadesService = Provide[Container.unidades_service], logger = Provide[Container.logger]):
        self.unidades_service = service
        self.logger = logger
        
    def get(self):
        """
        Lectura de todos los usuarios de la BD
        Implementa el acceso a todos los datos de usuarios.
        Es con el fin de manejar el respaldo de estos.
        """
        self.logger.debug(f"")

        d_rsp = self.unidades_service.listar_configuracion_equipos()
        status_code = d_rsp.pop('status_code', 500)
    
        # No mando detalles de los errores en respuestas x seguridad.
        if status_code == 200:
            nro_plcs = d_rsp.get(nro_plcs,0)
            l_plcs = d_rsp.get(l_plcs,[])
            nro_dlgs = d_rsp.get(nro_dlgs, 0)
            l_dlgs = d_rsp.get(l_dlgs, [])
            d_rsp = {  
                     'nro_plcs':nro_plcs, 'l_plcs': l_plcs,
                     'nro_dlgs':nro_dlgs, 'l_dlgs': l_dlgs
                     }
        elif status_code == 502:
            d_rsp = {'msg':"SERVICIO NO DISPONIBLE TEMPORALMENTE"}
        else:
            d_rsp = { }
    
        return d_rsp, status_code 
    
