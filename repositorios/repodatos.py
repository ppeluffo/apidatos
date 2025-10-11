#!/home/pablo/Spymovil/python/proyectos/APICOMMS_2025/.venv/bin/python3

class RepoDatos:
    """
    Repositorio que se encarga de consultar la BD Pgsql
    """
    
    def __init__(self, datasource, logger):
        self.datasource = datasource
        self.logger = logger
        
    def ping(self):
        """
        """
        self.logger.debug("")
        return self.datasource.ping()

    ##########################################################################

    def insertar_datos_bulk_online(self, l_datos_bulk=None):
        """
        """
        self.logger.debug("")
        return self.datasource.insertar_datos_bulk_online(l_datos_bulk)
        
    def insertar_datos_bulk_historica(self, l_datos_bulk=None):
        """
        """
        self.logger.debug("")
        return self.datasource.insertar_datos_bulk_historica(l_datos_bulk)
            
    def read_data_chunk(self, data_ptr=None):
        """
        """
        self.logger.debug("")
        return self.datasource.read_data_chunk(data_ptr)
    
    def update_data_ptr(self, user_id=None, data_ptr=None ):
        """
        """
        self.logger.debug("")
        return self.datasource.update_data_ptr(user_id, data_ptr )

    def leer_data_ptr_usuarios_activos(self, days_back=None):
        """
        """
        self.logger.debug("")
        return self.datasource.leer_data_ptr_usuarios_activos(days_back)
    
    def achicar_tb_online(self, min_ptr=None):
        """
        """
        self.logger.debug("")
        return self.datasource.achicar_tb_online(min_ptr)
    
    ##########################################################################

    def get_configuracion_unidad(self, unit_id=None):
        """
        """
        self.logger.debug("")
        
        return self.datasource.get_configuracion_unidad(unit_id)

    def set_configuracion_unidad(self, unit_id=None, jd_config=None):
        """
        """
        self.logger.debug("")
        
        return self.datasource.set_configuracion_unidad(unit_id, jd_config)

    ##########################################################################

    def recover_id_from_uid(self, uid=None):
        """
        """
        self.logger.debug("")
        
        return self.datasource.recover_id_from_uid(uid)
    
    def delete_rcd_by_uid(self, uid=None):
        """
        """
        self.logger.debug("")
        
        return self.datasource.delete_rcd_by_uid(uid)
            
    def delete_rcd_by_id(self, id=None):
        """
        """
        self.logger.debug("")
        
        return self.datasource.delete_rcd_by_id(id)
    
    def set_id_and_uid(self, id=None, uid=None):
        """
        """
        self.logger.debug("")
        
        return self.datasource.set_id_and_uid(id, uid)

    ##########################################################################

    def listar_configuracion_dlgs(self):
        """
        """
        self.logger.debug("")
        
        return self.datasource.listar_configuracion_dlgs()
        
    def listar_configuracion_plcs(self):
        """
        """
        self.logger.debug("")
        
        return self.datasource.listar_configuracion_plcs()
            
    ##########################################################################

    def listar_usuarios(self):
        """
        """
        self.logger.debug("")
        
        return self.datasource.listar_usuarios()
    
    def read_user_configuration(self, user=None):
        """
        """
        self.logger.debug("")
        
        return self.datasource.read_user_configuration(user)
    
    def create_new_user(self, user_id=None, label=None):
        """
        """
        self.logger.debug("")
        
        return self.datasource.create_new_user(user_id, label)
    
    def delete_user(self, user_id=None):
        """
        """
        self.logger.debug("")
        
        return self.datasource.delete_user(user_id)
    
