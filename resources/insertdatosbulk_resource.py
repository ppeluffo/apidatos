#!/home/pablo/Spymovil/python/proyectos/APICOMMS_2025/.venv/bin/python

from flask_restful import Resource, reqparse, request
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

        #parser = reqparse.RequestParser()
        #parser.add_argument('d_datos_bulk', type=dict, location='json',required=True)
        #args=parser.parse_args()
        #l_datos_bulk = args['d_datos_bulk']

        data = request.get_json()
        l_datos_bulk = data.get('d_datos_bulk', [])

        #self.logger.debug(f"l_datos_bulk={l_datos_bulk}")

        #for elem in l_datos_bulk:
        #    self.logger.debug(f"TIPO:{type(elem)}")
        #    self.logger.debug(f"ELEM:{elem}")

        assert isinstance(l_datos_bulk, list)
    
        d_rsp = self.datos_service.insertar_datos_bulk(l_datos_bulk)
        status_code = d_rsp.pop('status_code', 500)

        # No mando detalles de los errores en respuestas x seguridad.
        if status_code == 502:
            _ = d_rsp.pop('msg', '')
            d_rsp['msg'] = "SERVICIO NO DISPONIBLE TEMPORALMENTE"
        
        end = time.time()
        elapsed_time = (end - start) * 1000
        self.logger.info(f"Procesando {len(l_datos_bulk)} rcds. en {elapsed_time:.2f} msecs.")
        return d_rsp, status_code


