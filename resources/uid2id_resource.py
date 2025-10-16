#!/home/pablo/Spymovil/python/proyectos/APICOMMS_2025/.venv/bin/python

from flask_restful import Resource, reqparse, request
from utilidades.tolerant_json_load import tolerant_json_load
from flask import request

from dependency_injector.wiring import inject, Provide
from container import Container
from servicios.uid2id_service import Uid2idService

class Uid2idResource(Resource):

    @inject
    def __init__(self, service: Uid2idService = Provide[Container.uid2id_service], logger = Provide[Container.logger]):
        self.uid2id_service = service
        self.logger = logger
        
    def get(self):
        """
        Lee de la tabla de recover el id que corresponde al uid
        Se usa cuando un equipo viene con id=DEFAULT
        """
        self.logger.debug("")

        parser = reqparse.RequestParser()
        parser.add_argument('uid',type=str,location='args',required=True)
        args=parser.parse_args()
        uid = args['uid']
        
        d_rsp = self.uid2id_service.recover_id_from_uid(uid)
        status_code = d_rsp.pop('status_code', 500)

        # No mando detalles de los errores en respuestas x seguridad.
        if status_code == 200:
            uid = d_rsp.get('uid','')
            id = d_rsp.get('id','')
            d_rsp = {'uid':uid, 'id':id}
        elif status_code == 502:
            d_rsp = {'msg':"SERVICIO NO DISPONIBLE TEMPORALMENTE"}
        else:
            d_rsp = {}
    
        return d_rsp, status_code 
       
    def put(self):
        """
        Crea/actualiza la configuracion de una unidad.
        Recibimos un json con el UID/ID que almacenamos en la BD.
        """
        self.logger.debug("")

        # Safe json loads
        try:
            raw_body = request.data.decode("utf-8")
            if not raw_body:
                return {},400 
            d_params, reparado = tolerant_json_load(raw_body)

        except Exception as e:
            self.logger.error( f"{e}")
            return {}, 400

        if reparado:
            self.logger.info(f"d_params Reparado JSON !!")    
        self.logger.debug(f"d_params={d_params}")

        uid = d_params.get('uid',"")
        id = d_params.get('id',"")
        assert isinstance(uid, str)
        assert isinstance(id, str)
        
        d_rsp = self.uid2id_service.set_id_and_uid(id, uid)
        status_code = d_rsp.pop('status_code', 500)
        
        # No mando detalles de los errores en respuestas x seguridad.
        if status_code == 200:
            d_rsp = {}
        elif status_code == 502:
            d_rsp = {'msg':"SERVICIO NO DISPONIBLE TEMPORALMENTE"}
        else:
            d_rsp = {}
    
        return d_rsp, status_code 
    


 