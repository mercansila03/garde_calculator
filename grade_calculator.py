number=int(input("Öğrenci sayısı: "))
students={}

for i in range(number):
    name=input()
    midterm=int(input())
    final=int(input())
    students[name]=midterm , final

def not_hesapla(students,sorgu):
    if sorgu not in students:
        return "Öğrenci Bulunamadı"
    
    ort=(midterm * 0.4) + (final * 0.6)
    students[name]=midterm , final , ort
        
    if ort >= 60:
        return f"{name} - Ortalama: {ort:.2f} - Durum: GEÇTİ"
    else:
        return f"{name} - Ortalama: {ort:.2f} - Durum: KALDI"
                   
    
sorgu=input()
print(not_hesapla(students,sorgu))