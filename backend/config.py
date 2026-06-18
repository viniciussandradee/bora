import os

class Config:
    DEBUG = False
    TESTING = False
    SECRET_KEY = os.getenv("CHAVE_SECRETA", "chave-dev")

class DesenvolvimentoConfig(Config):
    DEBUG = True

class ProducaoConfig(Config):
    DEBUG = False

config = {
    "desenvolvimento": DesenvolvimentoConfig,
    "producao": ProducaoConfig,
    "default": DesenvolvimentoConfig
}
