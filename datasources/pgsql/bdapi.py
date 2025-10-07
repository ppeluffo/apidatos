#!/home/pablo/Spymovil/python/proyectos/APICOMMS_2025/.venv/bin/python
"""
Todas las funciones de la API responde con un diccionario d_res
El campo 'rsp' SIEMPRE ESTA PRESENTE y puede estar en 'OK' o en 'ERR'.
"""
from .models import Usuarios, Configuraciones, Online
from sqlalchemy import text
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
            self.logger.error(f"PgSQL {e}")
            d_rsp = {'status_code': 502,  'msg':f"{e}" }

        return d_rsp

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
 
    def read_configuracion_equipos(self):
        """
        Lee toda la tabla de configuraciones y la devuelve tal cual.
        """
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

    def read_user_configuration(self, user=None):
        """
        Lee toda la tabla de usuarios los datos del usuario user.
        """
        self.logger.debug("")

        try:
            with self.session_factory() as session:
                usuario = session.query(Usuarios).filter(Usuarios.user_id == user).first()
                if usuario is None:            
                    d_rsp = {'status_code': 204, 'usuario': usuario}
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
    


    

    