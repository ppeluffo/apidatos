#!/home/pablo/Spymovil/python/proyectos/APICOMMS_2025/.venv/bin/python

import json

class ConfigService:
    """
    """
    def __init__(self, repositorio, logger):
        self.repo = repositorio
        self.logger = logger

    def get_configuracion_unidad(self, unit_id=None):
        """
        Recibe una tupla y devuelve un diccionario.
        IN=(
            {'version': '1.1.0', 
             'BASE': {'ALMLEVEL': '10', 'SAMPLES': '1', 'PWRS_HHMM1': '1530', 'PWRS_HHMM2': '1550', 'PWRS_MODO': '1', 'TDIAL': '900', 'TPOLL': ..
             . (1784 characters truncated) ... LOT10': {'PRES': 0.0, 'TIME': '0000'}, 'SLOT11': {'PRES': 0.0, 'TIME': '0000'}}, 
             'CONSIGNA': {'ENABLE': 'FALSE', 'DIURNA': '730', 'NOCTURNA': '2300'}
             },)
        OUT= {'version': '1.1.0', 
             'BASE': {'ALMLEVEL': '10', 'SAMPLES': '1', 'PWRS_HHMM1': '1530', 'PWRS_HHMM2': '1550', 'PWRS_MODO': '1', 'TDIAL': '900', 'TPOLL': ..
             . (1784 characters truncated) ... LOT10': {'PRES': 0.0, 'TIME': '0000'}, 'SLOT11': {'PRES': 0.0, 'TIME': '0000'}}, 
             'CONSIGNA': {'ENABLE': 'FALSE', 'DIURNA': '730', 'NOCTURNA': '2300'}
             }

        """
        self.logger.debug("")
        
        d_rsp = self.repo.get_configuracion_unidad(unit_id)
        if d_rsp.get('status_code',0) == 200:
            # La BD devuelve una tupla !!
            jconfig = d_rsp['jconfig_raw'][0]
            assert isinstance(jconfig, dict)

            d_rsp = { 'status_code':200, 'jconfig': jconfig}

        return d_rsp
    
    def set_configuracion_unidad(self, unit_id=None, d_config=None):
        """
        """
        self.logger.debug("")      

        # El d_config como viene del request, lo debo re-serializar para que la BD no salte.
        # https://stackoverflow.com/questions/26745519/converting-dictionary-to-json
        #    
        return self.repo.set_configuracion_unidad(unit_id, d_config)

