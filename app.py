from flask import Flask
app= Flask(__name__)       #our app instance

##route page
@app.route('/home')
def home():
    return '<h2> Flask mastery series</h2>'

@app.route('/my_name')
def sandra():
    return '<h2> Sandra</h2>'

if __name__ =='__main__':
    app.run(debug=True)