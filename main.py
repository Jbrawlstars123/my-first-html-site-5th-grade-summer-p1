import random
from flask import *

app=Flask(__name__)

@app.route('/')
def home():
  return render_template('index.html')
  
  @app.route('/Coolcar.html')

  return render_template('index.html')

if __name__=='__main__':
  app.run(host='0.0.0.0',
         port=random.randint(2000,9000))









