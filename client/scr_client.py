import socket

class SRClient:
    def __init__(self, host='localhost', port=3001, buffer_size=4096):
        self.host = host
        self.port = port
        self.buffer_size = buffer_size
        self.sock = None
        self.connected = False
        
    def connect(self):
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        try:
            self.sock.connect((self.host, self.port))
            self.connected = True
            print(f"Connected to {self.host}:{self.port}") 
            
            # We must recieve the init string   
            init_msg = self.sock.recv(self.buffer_size).decode('utf-8')
            print(" Server (init): ",init_msg.strip())
            
            # Now we can send the init response
            bot_name = "(hotlap)"
            self.sock.send(bot_name.encode('utf-8'))
            
        except ConnectionRefusedError: 
            print(f"Could not connect to {self.host}:{self.port}")
            self.connected = False
            
    def send(self, command: str):
        if not self.connected:
            raise RuntimeError("Client not connected")
        
        if not command.endswith('\n'):
            command += '\n'
            
        self.sock.send(command.encode('utf-8'))
        
    def recieve(self) -> str:
        if not self.connected:
            raise RuntimeError("Client not connected")
        
        data = self.sock.recv(self.buffer_size).decode('utf-8')
        return data.strip()
    
    def close(self):
        if self.sock:
            self.sock.close()
        
        self.connected = False
        print("Connection closed")
        
        