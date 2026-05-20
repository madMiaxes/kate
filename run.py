import os
import sys
from pathlib import Path

if getattr(sys, 'frozen', False):
    os.environ['FLASK_CONFIG'] = 'portable'
    exe_dir = Path(sys.executable).parent
    uploads = exe_dir / 'uploads'
    uploads.mkdir(exist_ok=True)
elif os.environ.get('RAILWAY_STATIC_URL') or os.environ.get('PORT'):
    os.environ['FLASK_CONFIG'] = 'railway'

from app import create_app

config_name = os.environ.get('FLASK_CONFIG', 'default')
app = create_app(config_name)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)