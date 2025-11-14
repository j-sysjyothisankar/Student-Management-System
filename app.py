from flask import Flask,request,render_template,redirect
import mysql.connector

app=Flask(__name__)

mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sankar@418818",
    database="student"
    
)

@app.route('/')
def Home():
    return render_template('register.html')



@app.route('/register',methods=['POST'])
def Register():
    sid=request.form['sid']
    sname=request.form['sname']
    smarks=request.form['smarks']
    scourse=request.form['scourse']
    spno=request.form['spno']

    cursor=mydb.cursor()
    cursor.execute('INSERT INTO data(sid,sname,smarks,scourse,spno)values(%s,%s,%s,%s,%s)',(sid,sname,smarks,scourse,spno))
    mydb.commit()
    cursor.close()

    return redirect('/view')

@app.route('/view')
def View():
    cursor=mydb.cursor()
    cursor.execute('select * from data')
    query=cursor.fetchall()
    return render_template('view.html',result=query)

@app.route('/edit/<sid>')
def Edit(sid):
    cursor=mydb.cursor()

    cursor.execute('SELECT * FROM data WHERE sid=%s',(sid,))
    result=cursor.fetchone()

    cursor.close()
    return render_template('edit.html',result=result)
@app.route('/update',methods=['POST'])
def Update():
    sid=request.form['sid']
    sname=request.form['sname']
    smarks=request.form['smarks']
    scourse=request.form['scourse']
    spno=request.form['spno']

    cursor=mydb.cursor()
    cursor.execute("""UPDATE data set sname=%s,smarks=%s,scourse=%s,spno=%s WHERE sid=%s""",(sname,smarks,scourse,spno,sid))
    mydb.commit()
    cursor.close()


    return redirect('/view')


@app.route('/delete/<int:sid>') 

def Delete(sid):
    cursor=mydb.cursor()
    cursor.execute('DELETE FROM data WHERE sid=%s',(sid,))
    mydb.commit()
    cursor.close()

    return redirect('/view')
if __name__ == '__main__':
    app.run(debug=True)