from time import time
from dataclasses import dataclass
import asyncio

from typing import List

from config import DeviceConfig

from tapo import ApiClient

@dataclass
class DeviceStatus:
    device_on: str
    power: int
    rssi: int
#end

class Devices:
    def __init__(self, config_list : List[DeviceConfig]):
        self.last_refresh = 0
        self.config_list = config_list
        self.status_list = [DeviceStatus('unknown', 0, 0)]*len(self.config_list)
        # asyncio.run(self.refresh_data())
    #end
    
    async def refresh_data(self):
        if time() - self.last_refresh < 4:
            return
        
        self.last_refresh = time()
        
        for idx, config in enumerate(self.config_list):
            client = ApiClient(config.username, config.password)
            device = await client.p110(config.ip)

            try:
                device_info = (await device.get_device_info()).to_dict()
                self.status_list[idx].device_on = 'on' if device_info['device_on'] is True else 'off'
                self.status_list[idx].rssi = device_info['rssi']
                # print(f"Device info: {device_info['device_on']}, {device_info['rssi']}")
            except Exception:
                self.status_list[idx].device_on = 'unknown'
                self.status_list[idx].rssi = device_info['rssi']

            try:
                current_power = (await device.get_current_power()).to_dict()
                # print(f"Current power: {current_power['current_power']}")
                self.status_list[idx].power = int(current_power['current_power'])
            except Exception:
                self.status_list[idx].power = 0
        #end
    #end
        
    async def control(self, index, action):
        config = self.config_list[index]
        
        client = ApiClient(config.username, config.password)
        device = await client.p110(config.ip)
        
        if action == 'on':
            await device.on()
            
        if action == 'off':
            await device.off()
    #end
#end
