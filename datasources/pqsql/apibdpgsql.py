#!/home/pablo/Spymovil/python/proyectos/APICOMMS_2025/.venv/bin/python
"""
Todas las funciones de la API responde con un diccionario d_res
El campo 'rsp' SIEMPRE ESTA PRESENTE y puede estar en 'OK' o en 'ERR'.
"""
from .models import Usuarios, Configuraciones, Online, RecoverId, Historica
from sqlalchemy import text
from sqlalchemy import cast
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.dialects.postgresql import insert

from datetime import datetime, timedelta

from config import settings


class ApiBdPgsql:

    def __init__(self, session_factory, logger):
        self.session_factory = session_factory
        self.logger = logger

    def ping(self):
        """
        Si el server responde, el ping da True.
        Si no responde, sale por exception.
        """
        self.logger.debug(f"")

        try:
            with self.session_factory() as session:
                session.execute(text("SELECT 1"))
                d_rsp = {'status_code': 200,
                         'version': settings.API_VERSION,
                         "SQL_HOST": settings.PGSQL_HOST,
                         "SQL_PORT": settings.PGSQL_PORT }
        except Exception as e:
            self.logger.error(f"PgSQL Error: {e}")
            d_rsp = {'status_code': 502,  'msg':f"{e}" }

        return d_rsp

    ##########################################################################
    
    def achicar_tb_online(self, min_ptr=None):
        """
        Acorta la tabla online para que queden registros a partir de min_ptr
        """
        self.logger.debug("")

        try:
            with self.session_factory() as session:
                session.query(Online).filter(Online.id < min_ptr).delete(synchronize_session=False)
                session.commit()
                d_rsp = {'status_code': 200}        

        except Exception as e:
            self.logger.error(f"{e}")
            d_rsp = {'status_code': 502,  'msg':f"{e}" }

        return d_rsp
            
    def leer_data_ptr_usuarios_activos(self, days_back=None):
        """
        Lee los usuarios cuya fecha_ultimo_acceso es mayor a now()-days_back.
        """
        self.logger.debug("")

        target_date = datetime.now() - timedelta(hours=48)

        try:
            with self.session_factory() as session:
                data = session.query(Usuarios.data_ptr).filter(Usuarios.fecha_ultimo_acceso > target_date).all()
                if len(data) == 0:
                    d_rsp = { 'status_code': 204, 'data': data }
                else:
                    d_rsp = { 'status_code': 200, 'data': data}        

        except Exception as e:
            self.logger.error(f"{e}")
            d_rsp = {'status_code': 502,  'msg':f"{e}" }

        return d_rsp

    def insertar_datos_bulk_historica(self, l_datos_bulk=None):
        """
        l_datos_bulk es una lista de tuplas (sfechadata, sfechasys, id, key, value)
        """
        self.logger.debug("")

        try:
            with self.session_factory() as session:
                session.bulk_insert_mappings(Historica, l_datos_bulk)
                session.commit()
                d_rsp = { 'status_code': 200}        

        except Exception as e:
            self.logger.error(f"{e}")
            d_rsp = {'status_code': 502,  'msg':f"{e}" }

        return d_rsp 
    
    def insertar_datos_bulk_online(self, l_datos_bulk=None):
        """
        l_datos_bulk es una lista de tuplas (sfechadata, sfechasys, id, key, value)
        """
        self.logger.debug("")

        try:
            with self.session_factory() as session:
                session.bulk_insert_mappings(Online, l_datos_bulk)
                session.commit()
                d_rsp = { 'status_code': 200}        

        except Exception as e:
            self.logger.error(f"{e}")
            d_rsp = {'status_code': 502,  'msg':f"{e}" }

        return d_rsp   
               
    def read_data_chunk(self, data_ptr=None):
        """
        """
        self.logger.debug("")

        # Leo un chunk de datos desde el ultimo enviado
        try:
            with self.session_factory() as session:
                chunk_data = session.query(Online).filter(Online.id > data_ptr).limit(settings.MAX_CHUNK_SIZE).all()
                if len(chunk_data) == 0:
                    d_rsp = { 'status_code': 204, 'chunk_data': chunk_data}
                else:
                    d_rsp = { 'status_code': 200, 'chunk_data': chunk_data}        

        except Exception as e:
            self.logger.error(f"{e}")
            d_rsp = {'status_code': 502,  'msg':f"{e}" }

        return d_rsp
    
    def update_data_ptr(self, user_id=None, data_ptr=None ):
        """
        """
        self.logger.debug("")    
        
        try:
            with self.session_factory() as session:
                user = session.query(Usuarios).filter(Usuarios.user_id == user_id).first()
                user.data_ptr = data_ptr
                session.commit()
                d_rsp = { 'status_code': 200}

        except Exception as e:
            self.logger.error(f"{e}")
            d_rsp = {'status_code': 502,  'msg':f"{e}" }

        return d_rsp
        
    ##########################################################################
    
    def get_configuracion_unidad(self, unit_id=None):
        """
        Retorna la configuracion de la unidad tal cual se lee.
        Retorna el campo jconfig de la base de datos.
        JCONFIG_RAW=(
            {'version': '1.1.0', 
             'BASE': {'ALMLEVEL': '10', 'SAMPLES': '1', 'PWRS_HHMM1': '1530', 'PWRS_HHMM2': '1550', 'PWRS_MODO': '1', 'TDIAL': '900', 'TPOLL': ..
             . (1784 characters truncated) ... LOT10': {'PRES': 0.0, 'TIME': '0000'}, 'SLOT11': {'PRES': 0.0, 'TIME': '0000'}}, 
             'CONSIGNA': {'ENABLE': 'FALSE', 'DIURNA': '730', 'NOCTURNA': '2300'}
             },)
        La respuesta es una tupla por lo tanto el valor real es t[0]

        SIEMPRE EL DATASOURCE DEVUELVE LO QUE OBTIENE DE LA BASE DE DATOS !!.
        LO MODIFICA EL SERVICIO !!.
        """
        self.logger.debug("")

        try:
            with self.session_factory() as session:
                jconfig_raw = session.query(Configuraciones.jconfig).filter(Configuraciones.unit_id == unit_id).first()
                if jconfig_raw is None:
                    status_code = 204
                else:
                    status_code = 200
                d_rsp = {'status_code': status_code, 'jconfig_raw': jconfig_raw }

        except Exception as e:
            self.logger.error(f"{e}")
            d_rsp = { 'status_code': 400, 'msg': e}

        return d_rsp

    def set_configuracion_unidad(self, unit_id=None, d_config=None):
        """
        Guarda (actualiza) el dconfig de la unidad
       
        Puede generar el error:
        there is no unique or exclusion constraint matching the ON CONFLICT specification
        que indica que la tabla no tiene una restriccion correcta.
        Hay que dar el comando:
        ALTER TABLE configuraciones
        ADD CONSTRAINT configuraciones_unit_id_key UNIQUE (unit_id);
        """
        self.logger.debug("")

        try:
            with self.session_factory() as session:
                stmt = insert(Configuraciones).values(unit_id=unit_id, jconfig=d_config)
                stmt = stmt.on_conflict_do_update( 
                                    index_elements=['unit_id'],        # campo que define el conflicto
                                    set_={'jconfig': d_config}      # qué actualizar si ya existe
                                    )
                session.execute(stmt)
                session.commit()
                d_rsp = {'status_code': 200 }

        except Exception as e:
            self.logger.error(f" {str(e)}")
            d_rsp = { 'status_code': 502, 'msg':e }

        return d_rsp

    ##########################################################################

    def recover_id_from_uid(self, uid=None):
        """
        Retorna la configuracion de la unidad 
        """
        self.logger.debug("")

        try:
            with self.session_factory() as session:
                recoverid_rcd = session.query(RecoverId).filter(RecoverId.uid == uid).first()
                if recoverid_rcd is None:
                    d_rsp = {'status_code': 204, 'recoverid_rcd': recoverid_rcd }
                else:    
                    d_rsp = {'status_code': 200, 'recoverid_rcd': recoverid_rcd }

        except Exception as e:
            self.logger.error(f"PgSQL {e}")
            d_rsp = {'status_code': 502,  'msg':f"{e}" }

        return d_rsp          

    def delete_rcd_by_uid(self, uid=None):
        """
        Borra un registro de recoverid por UID 
        """
        self.logger.debug("")

        try:
            # This gives you a list of ORM objects (DatosHistoricos instances), not rows.
            with self.session_factory() as session:
                session.query(RecoverId).filter(RecoverId.uid == uid).delete(synchronize_session=False)
                session.commit()
                d_rsp = {'status_code': 200, 'uid':uid }

        except Exception as e:
            self.logger.error(f"PgSQL {e}")
            d_rsp = {'status_code': 502,  'msg':f"{e}" }

        return d_rsp  

    def delete_rcd_by_id(self, id=None):
        """
        Borra un registro de recoverid por ID 
        """
        self.logger.debug("")

        try:
            # This gives you a list of ORM objects (DatosHistoricos instances), not rows.
            with self.session_factory() as session:
                session.query(RecoverId).filter(RecoverId.id == id).delete(synchronize_session=False)
                session.commit()
                d_rsp = {'status_code': 200}
                
        except Exception as e:
            self.logger.error(f"PgSQL {e}")
            d_rsp = {'status_code': 502,  'msg':f"{e}" }

        return d_rsp 

    def set_id_and_uid(self, id=None, uid=None):
        """
        Guarda (actualiza) un registro uid-id de la tabla recoverid
        """
        self.logger.debug("")

        try:
            with self.session_factory() as session:
                new_rcd = RecoverId(uid=uid, id=id)
                _ = session.add(new_rcd)
                session.commit()
                d_rsp = {'status_code': 200, 'uid':uid, 'id':id}

        except Exception as e:
            self.logger.error(f"PgSQL {e}")
            d_rsp = {'status_code': 502,  'msg':f"{e}" }

        return d_rsp       

    ##########################################################################

    def listar_configuracion_plcs(self):
        """
        Lee toda la tabla de configuraciones y la devuelve solo la lista de PLC.
        """
        self.logger.debug("")

        try:
            with self.session_factory() as session:
                plcs_raw = session.query(Configuraciones.unit_id).where(cast(Configuraciones.jconfig, JSONB).has_key("MEMBLOCK")).all()
                if len(plcs_raw) == 0:
                    d_rsp = {'status_code': 204, 'plcs_raw': plcs_raw }
                else:
                    d_rsp = {'status_code': 200, 'plcs_raw': plcs_raw }

        except Exception as e:
            self.logger.error(f"PgSQL {e}")
            d_rsp = {'status_code': 502,  'msg':f"{e}" }

        return d_rsp

    def listar_configuracion_dlgs(self):
        """
        Lee toda la tabla de configuraciones y la devuelve solo la lista de DLG.
        """
        self.logger.debug("")

        try:
            with self.session_factory() as session:
                dlgs_raw = session.query(Configuraciones.unit_id).where(cast(Configuraciones.jconfig, JSONB).has_key("BASE")).all()
                if len(dlgs_raw) == 0:
                    d_rsp = {'status_code': 204, 'dlgs_raw': dlgs_raw }
                else:
                    d_rsp = {'status_code': 200, 'dlgs_raw': dlgs_raw }

        except Exception as e:
            self.logger.error(f"PgSQL {e}")
            d_rsp = {'status_code': 502,  'msg':f"{e}" }

        return d_rsp

    """
    def listar_configuracion_equipos(self):
        
        # Lee toda la tabla de configuraciones y la devuelve tal cual.

        self.logger.debug("")

        try:
            with self.session_factory() as session:
                configuraciones = session.query(Configuraciones).all()
                if len(configuraciones) == 0:
                    d_rsp = {'status_code': 204, 'configuraciones': configuraciones }
                else:
                    d_rsp = {'status_code': 200, 'configuraciones': configuraciones }

        except Exception as e:
            self.logger.error(f"{e}")
            d_rsp = {'status_code': 502,  'msg':f"{e}" }

        return d_rsp 
    """

    ##########################################################################
    #  
    def listar_usuarios(self):
        """
        Lee toda la tabla de usuarios y la devuelve tal cual.
        """
        self.logger.debug("")

        try:
            with self.session_factory() as session:
                usuarios = session.query(Usuarios).all()
                if len(usuarios) == 0:
                    d_rsp = {'status_code': 204, 'usuarios': usuarios}
                else:
                    d_rsp = {'status_code': 200, 'usuarios': usuarios}

        except Exception as e:
            self.logger.error(f"{e}")
            d_rsp = {'status_code': 502,  'msg':f"{e}" }

        return d_rsp
 
    def read_user_configuration(self, user=None):
        """
        Lee toda la tabla de usuarios los datos del usuario user.
        """
        self.logger.debug("")

        try:
            with self.session_factory() as session:
                usuario = session.query(Usuarios).filter(Usuarios.user_id == user).first()
                if usuario is None:            
                    d_rsp = { 'status_code': 204 }
                else:
                    d_rsp = {'status_code': 200, 'usuario': usuario}

        except Exception as e:
            self.logger.error(f"{e}")
            d_rsp = {'status_code': 502,  'msg':f"{e}" }

        return d_rsp

    def create_new_user(self, user_id=None, label=None):
        """
        """
        self.logger.debug("")

        try:
            with self.session_factory() as session:
                new_user = Usuarios(user_id=user_id, label=label)
                _ = session.add(new_user)
                session.commit()
                d_rsp = {'status_code': 200, 'user_id': user_id}

        except Exception as e:
            self.logger.error(f"{e}")
            d_rsp = {'status_code': 502,  'msg':f"{e}" }

        return d_rsp

    def delete_user(self, user_id=None):
        """
        """
        self.logger.debug("")

        try:
            with self.session_factory() as session:
                session.query(Usuarios).filter(Usuarios.user_id == user_id).delete(synchronize_session=False)
                session.commit()
                d_rsp = {'status_code': 200}

        except Exception as e:
            self.logger.error(f"{e}")
            d_rsp = {'status_code': 502,  'msg':f"{e}" }

        return d_rsp