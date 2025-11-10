import os

from dataclasses import dataclass

@dataclass
class DeviceConfig:
    username: str
    password: str
    ip: str
#end

class Config:
    def __init__(self):
        tapo_config_string = os.getenv('TAPO')
        self.TAPO = [DeviceConfig(*t.split(',')) for t in tapo_config_string.split(';') if len(t)>3]
        self.HTTP_IP = os.getenv('HTTP_IP', '0.0.0.0')
        self.HTTP_PORT = int(os.getenv('HTTP_PORT', '80'))
        
        print(f'Tapo Devices ({len(self.TAPO)}):')
        for t in self.TAPO:
            print(f' - {t.username} {t.password} {t.ip}')
    #end
#end
