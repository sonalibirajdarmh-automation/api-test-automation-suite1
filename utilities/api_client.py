import requests
from config.config import TIMEOUT
from utilities.logger import get_logger
class ApiClient:
    timeout=TIMEOUT
    logger=get_logger()

    def get(self,url):
        self.logger.info(f"GET Request: {url}")
        response = requests.get(url,timeout=self.timeout)
        self.logger.info(f"GET Response: {response.status_code}")
        return response
    def post(self,url,payload):
        self.logger.info(f"POST Request: {url}")
        response = requests.post(url,payload,timeout=self.timeout)
        self.logger.info(f"POST Response: {response.status_code}")
        return response
    def put(self,url,payload):
        self.logger.info(f"PUT Request: {url}")
        response = requests.put(url,payload,timeout=self.timeout)
        self.logger.info(f"PUT Response: {response.status_code}")
        return response
    def delete(self,url):
        self.logger.info(f"DELETE Request: {url}")
        response = requests.delete(url,timeout=self.timeout)
        self.logger.info(f"DELETE Response: {response.status_code}")
        return response


