#import socket module
from socket import *

# create an IPv4 TCP socket
#Fill in start
serversocket = socket(AF_INET, SOCK_STREAM)
#Fill in end
# Prepare a sever socket
serversocket.bind(("localhost", 6789))

# Listen for connections from client
#Fill in start
serversocket.listen(1)
#Fill in end

while True:
    # Establish the connection
    print ("Ready to serve...")
    #Fill in start
    connectionSocket, addr = serversocket.accept()
    #Fill in end
    try:
        message = #Fill in start 
        message = connectionSocket.recv(1024).decode()
         #Fill in end
        message_split = message.split()
        if len(message_split) <= 1:
            # Small connection from browser - ignore
            connectionSocket.close()
            continue
            
        filename = message_split[1]
        f = open(filename[1:], "rb")
        outputdata = f.read()
        
        # Send one HTTP header line into socket
        #Fill in start
        connectionSocket.send("HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n".encode())    
        #Fill in end
        
        # Send the content of the requested file to the client
        #Fill in start
        connectionSocket.send(outputdata)
        #Fill in end
        
        # Close client socket
        #Fill in start
        connectionSocket.close()     
        #Fill in end        
    except IOError:
        # Send response message for file not found
        #Fill in start     
        connectionSocket.send("HTTP/1.1 404 Not Found\r\n\r\n".encode())
        #Fill in end
        
        # Close client socket
        #Fill in start     
        connectionSocket.close()
        #Fill in end
    except KeyboardInterrupt:
        # User pressed Ctrl+C, exit gracefully
        break
        
# Close server connection
serversocket.close()
