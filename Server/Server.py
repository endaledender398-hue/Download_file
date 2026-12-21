from flask import Flask, send_file

app = Flask(__name__)

@app.route('/download_button')
def download_file():
  return send_file('./Student_Data.xlsx', as_attachment=True)

print('server is runing at port 5000')
app.run( port= 5000, debug=True)
  