# Import Library
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# Membuat variabel fuzzy dan semestanya
suhu = ctrl.Antecedent(np.arange(0,41), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0,101), 'kelembapan')
kecepatan = ctrl.Consequent(np.arange(0,101), 'kecepatan')

# Himpunan fuzzy suhu
suhu['Dingin'] = fuzz.zmf(suhu.universe, 0, 15)
suhu['Hangat'] = fuzz.trapmf(suhu.universe, [10,15,25,30])
suhu['Panas'] = fuzz.smf(suhu.universe, 25, 40)

# Himpunan fuzzy kelembapan
kelembapan['Kering'] = fuzz.trimf(kelembapan.universe, [0,20,40])
kelembapan['Normal'] = fuzz.trimf(kelembapan.universe, [30,50,70])
kelembapan['Basah'] = fuzz.trimf(kelembapan.universe, [60,80,100])

# Himpunan fuzzy kecepatan
kecepatan['Lambat'] = fuzz.trapmf(kecepatan.universe, [0, 0, 10, 50])
kecepatan['Sedang'] = fuzz.trimf(kecepatan.universe, [30, 50, 70])
kecepatan['Tinggi'] = fuzz.trapmf(kecepatan.universe, [50,90,100,100])

suhu.view()
kelembapan.view()
kecepatan.view()

# Rule base
aturan1 = ctrl.Rule(suhu['Dingin'] & kelembapan['Kering'], kecepatan['Lambat'])
aturan2 = ctrl.Rule(suhu['Dingin'] & kelembapan['Normal'], kecepatan['Lambat'])
aturan3 = ctrl.Rule(suhu['Dingin'] & kelembapan['Basah'], kecepatan['Lambat'])
aturan4 = ctrl.Rule(suhu['Hangat'] & kelembapan['Kering'], kecepatan['Sedang'])
aturan5 = ctrl.Rule(suhu['Hangat'] & kelembapan['Normal'], kecepatan['Sedang'])
aturan6 = ctrl.Rule(suhu['Hangat'] & kelembapan['Basah'], kecepatan['Tinggi'])
aturan7 = ctrl.Rule(suhu['Panas'] & kelembapan['Kering'], kecepatan['Sedang'])
aturan8 = ctrl.Rule(suhu['Panas'] & kelembapan['Normal'], kecepatan['Tinggi'])
aturan9 = ctrl.Rule(suhu['Panas'] & kelembapan['Basah'], kecepatan['Tinggi'])

# Inference Engine dan Sistem fuzzy
engine = ctrl.ControlSystem([aturan1,aturan2,aturan3,aturan4,aturan5,aturan6,aturan7,aturan8,aturan9])
system = ctrl.ControlSystemSimulation(engine)

# Pengujian
system.input['suhu'] = 25
system.input['kelembapan'] = 30
system.compute()
print(system.output['kecepatan'])
kecepatan.view(sim=system)
input("Tekan ENTER untuk melanjutkan")