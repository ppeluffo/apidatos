#!/home/pablo/Spymovil/python/proyectos/APICOMMS_2025/.venv/bin/python

from flask_restful import Resource, reqparse
from dependency_injector.wiring import inject, Provide
from container import Container
from servicios.housekeeping_service import HouseKeepingService

class HouseKeepingResource(Resource):

    @inject
    def __init__(self, service: HouseKeepingService = Provide[Container.housekeeping_service], logger = Provide[Container.logger]):
        self.housekeeping_service = service
        self.logger = logger
        
    def get(self):
        # Solicito el servicio correspondiente.
        self.logger.debug("")
            
        d_rsp = self.housekeeping_service.do_housekeeping()
        status_code = d_rsp.pop('status_code', 500)

        # No mando detalles de los errores en respuestas x seguridad.
        if status_code == 502:
            _ = d_rsp.pop('msg', '')
            d_rsp['msg'] = "SERVICIO NO DISPONIBLE TEMPORALMENTE"
        
        return d_rsp, status_code
    


