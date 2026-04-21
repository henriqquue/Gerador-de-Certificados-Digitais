from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import hashes
from cryptography import x509
from cryptography.x509.oid import NameOID
import datetime

print("teste")
def gerar_certificado_simulado():
    print("Iniciando a geração de par de chaves RSA (2048 bits)")

    chave_privada = rsa.generate_private_key(
        public_exponent = 65537,
        key_size = 2048
    )

    print("Definindo os atributos do certificado (Simulação ICP-Brasil)...")
    atributos_nome = x509.Name([
        x509.NameAttribute(NameOID.COUNTRY_NAME, u"BR"),
        x509.NameAttribute(NameOID.STATE_OR_PROVINCE_NAME, u"Tocantins"),
        x509.NameAttribute(NameOID.LOCALITY_NAME, u"Palmas"),
        x509.NameAttribute(NameOID.ORGANIZATION_NAME, u"Organizacao Simulada LTDA"),
        x509.NameAttribute(NameOID.COMMON_NAME, u"Usuário de Teste"),
    ])

    data_inicio = datetime.datetime.now(datetime.timezone.utc)
    data_termino = data_inicio + datetime.timedelta(days=365)

    print("Construindo e assinando o certificado X.509")

    certificado = (
        x509.CertificateBuilder()
        .subject_name(atributos_nome)
        .issuer_name(atributos_nome)
        .public_key(chave_privada.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(data_inicio)
        .not_valid_after(data_termino)
        .sign(chave_privada, hashes.SHA256())
        )
    
    print("Salvando os arquivos...")

    with open("private_key,pem", "wb") as f:
        f.write(chave_privada.private_bytes(
            encoding = serialization.Encoding.PEM,
            format = serialization.PrivateFormat.TraditionalOpenSSL,
            encryption_algorithm=serialization.NoEncryption()
        ))

    with open("certificate.pem", "wb") as f:
        f.write(certificado.public_bytes(serialization.Encoding.PEM))

    print("\nSucesso! Arquivos gerados: ")
    print("= Private key.pem (MANTENHA EM SEGREDO)")
    print("- certificate.pem (Público)")
          
    


if __name__ == "__main__":
    gerar_certificado_simulado()