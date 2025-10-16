#!/home/pablo/Spymovil/python/proyectos/APICOMMS_2025/.venv/bin/python

from flask_restful import Resource, reqparse, request
from utilidades.tolerant_json_load import tolerant_json_load
from dependency_injector.wiring import inject, Provide
from container import Container
from servicios.datos_service import DatosService
import time

class InsertDatosBulkResource(Resource):

    @inject
    def __init__(self, service: DatosService = Provide[Container.datos_service], logger = Provide[Container.logger]):
        self.datos_service = service
        self.logger = logger
        
    def post(self):
        """
        Recibe una lista de datos para insertar en modo bulk
        Es la misma l_datastruct que genera la apiredis cuando usamos dequeuerxlines
        """
        start = time.time()

        self.logger.debug("")

        # Safe json loads
        try:
            raw_body = request.data.decode("utf-8")
            if not raw_body:
                return {},400 
            l_datos_bulk, reparado = tolerant_json_load(raw_body)

        except Exception as e:
            self.logger.error( f"{e}")
            return {}, 400

        if reparado:
            self.logger.info(f"d_params Reparado JSON !!")    
        self.logger.debug(f"l_datos_bulk={l_datos_bulk}")

        #l_datos_bulk = request.get_json()

        assert isinstance(l_datos_bulk, list)
    
        d_rsp = self.datos_service.insertar_datos_bulk(l_datos_bulk)
        status_code = d_rsp.pop('status_code', 500)

        # No mando detalles de los errores en respuestas x seguridad.
        # No mando detalles de los errores en respuestas x seguridad.
        if status_code == 200:
            d_rsp = {}
        elif status_code == 502:
            d_rsp = {'msg':"SERVICIO NO DISPONIBLE TEMPORALMENTE"}
        else:
            d_rsp = {}
        
        end = time.time()
        elapsed_time = (end - start) * 1000
        self.logger.info(f"Insertando {len(l_datos_bulk)} rcds. en {elapsed_time:.2f} msecs.")
        
        return d_rsp, status_code


