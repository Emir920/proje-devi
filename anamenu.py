def  anamenu():
    print("══════════════════════════════════════════════════════════════")
    print("║  1-hesapla                                                 ║")
    print("║  2oyunlar                                                  ║")
    print("║  3-                                                        ║")
    print("║  4-                                                        ║")
    print("║  5-                                                        ║")
    print("║  6-                                                        ║")
    print("║  7-                                                        ║")
    print("║  8-                                                        ║")
    print("║  9-                                                        ║")
    print("║ 10-                                                        ║")
    print("║                   seçiminiz nedir                          ║")
    print("══════════════════════════════════════════════════════════════")
    secim = input()

    if secim == "1":
        print("demek hesap yapıcaksın")
        import moduller.hesapmakinesi
        moduller.hesapmakinesi.hesapmenu()
    if secim == "2":
        print ("demek oyun oynicaksın")

anamenu()
