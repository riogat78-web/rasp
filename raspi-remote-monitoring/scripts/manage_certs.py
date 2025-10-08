import os
import sys
import ssl
import argparse

def create_self_signed_cert(cert_dir):
    if not os.path.exists(cert_dir):
        os.makedirs(cert_dir)

    # Generate a self-signed certificate
    cert_file = os.path.join(cert_dir, 'selfsigned.crt')
    key_file = os.path.join(cert_dir, 'selfsigned.key')

    if not os.path.exists(cert_file) or not os.path.exists(key_file):
        print("Generating self-signed certificate...")
        # Create a self-signed certificate
        ssl_cmd = f"openssl req -x509 -nodes -days 365 -newkey rsa:2048 -keyout {key_file} -out {cert_file} -subj '/CN=localhost'"
        os.system(ssl_cmd)
        print(f"Certificate created at {cert_file}")
        print(f"Key created at {key_file}")
    else:
        print("Certificate and key already exist.")

def main():
    parser = argparse.ArgumentParser(description="Manage SSL certificates for the Raspberry Pi remote monitoring application.")
    parser.add_argument('--cert-dir', type=str, default='./certs', help='Directory to store SSL certificates')
    args = parser.parse_args()

    create_self_signed_cert(args.cert_dir)

if __name__ == "__main__":
    main()