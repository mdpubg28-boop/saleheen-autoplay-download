import io, os, zipfile
from cryptography.fernet import Fernet
with open("app.bin","rb") as f:
    archive=Fernet(os.environ["BUNDLE_KEY"]).decrypt(f.read())
zipfile.ZipFile(io.BytesIO(archive)).extractall()
