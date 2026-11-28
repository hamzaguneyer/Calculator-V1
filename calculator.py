import sys
from PyQt6.QtWidgets import(
     QApplication, QWidget, QLabel, QLineEdit,QHBoxLayout, QPushButton, QVBoxLayout
)

app = QApplication(sys.argv)

pencere = QWidget()
pencere.setWindowTitle('Hesap Makinesi V1')
pencere.resize(400,300)

etiket = QLabel('Sayıları Giriniz !')
kutu1 = QLineEdit()
kutu2 = QLineEdit()

cevap_etiketi = QLabel('Cevap : ')

buton1 = QPushButton(' + ')
buton2 = QPushButton(' - ')
buton3 = QPushButton(' X ')
buton4 = QPushButton('/')

def hesapla(islem):
    sayi1 = int(kutu1.text())   
    sayi2 = int(kutu2.text())
    if islem == '+':
        sonuc = sayi1 + sayi2 
    elif islem == '-':
        sonuc = sayi1 - sayi2
    elif islem == '*':
        sonuc = sayi1 * sayi2 
    elif islem == '/':
        sonuc = sayi1 / sayi2  
    cevap_etiketi.setText(str(sonuc))        

buton1.clicked.connect(lambda: hesapla('+'))
buton2.clicked.connect(lambda: hesapla('-'))    
buton3.clicked.connect(lambda: hesapla('*'))
buton4.clicked.connect(lambda: hesapla('/'))   



duzen = QVBoxLayout()
duzen.addWidget(etiket)
duzen.addWidget(kutu1)
duzen.addWidget(kutu2)
duzen.addWidget(cevap_etiketi)

butonlar = QHBoxLayout()
butonlar.addWidget(buton1)
butonlar.addWidget(buton2)
butonlar.addWidget(buton3)
butonlar.addWidget(buton4)
duzen.addLayout(butonlar)

pencere.setLayout(duzen)

pencere.show()
sys.exit(app.exec())