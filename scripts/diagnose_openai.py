import os
from dotenv import load_dotenv
load_dotenv()
print('cwd:', os.getcwd())
print('OPENAI_API_KEY present:', bool(os.environ.get('OPENAI_API_KEY')))
print('OPENAI_API_KEY prefix:', os.environ.get('OPENAI_API_KEY')[:10] if os.environ.get('OPENAI_API_KEY') else '')
print('MLFLOW_TRACKING_URI', os.environ.get('MLFLOW_TRACKING_URI'))
print('DEBUG', os.environ.get('DEBUG'))
from app.config import get_settings
settings = get_settings()
print('settings.model_name', settings.model_name)
print('settings.postgres_host', settings.postgres_host)
print('settings.mlflow_tracking_uri', settings.mlflow_tracking_uri)
print('Initializing chat model...')
from langchain.chat_models import init_chat_model
model = init_chat_model(settings.model_name, model_provider='openai', temperature=0)
print('Chat model initialized:', model)
try:
    resp = model.invoke([{'role': 'user', 'content': 'Say hello.'}])
    print('OpenAI response:', resp.content)
except Exception as e:
    print('OpenAI call failed:', repr(e))
