#!/home/pablo/Spymovil/python/proyectos/APICOMMS_2025/.venv/bin/python3

class RepoPgsql:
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
        
    def listar_usuarios(self):
        """
        """
        self.logger.debug("")
        return self.datasource.listar_usuarios()
    
    def read_configuracion_equipos(self):
        """
        """
        self.logger.debug("")
        return self.datasource.read_configuracion_equipos()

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
    
