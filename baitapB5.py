def doc_tuoi_an_toan(gia_tri):
    try:
        return int(gia_tri)
    except ValueError:
        return None


print(doc_tuoi_an_toan("hai muoi"))
print(doc_tuoi_an_toan("20"))