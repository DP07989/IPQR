import socket

def get_local_ip():
    # Create a UDP socket
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # We don't actually need to connect to this address,
        # but attempting to do so forces the OS to choose a local IP.
        s.connect(('10.255.255.255', 1))
        local_ip = s.getsockname()[0]
    except Exception:
        # Fallback if there is no active network connection
        local_ip = 'FAILURE'
    finally:
        s.close()

    return local_ip