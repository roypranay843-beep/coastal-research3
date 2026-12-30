from engine import *
import hashlib
model=Path(__file__).with_name('Final_CatBoost_Model.cbm').read_bytes()
assert model[:4]==b'CBM1' and all(k.encode() in model for k in FEATURES)
print(hashlib.sha256(model).hexdigest())
x=pd.DataFrame([[27,4,1,26,78,0,1,88.22,21.3,4,1,4,4,4,4,8,4,0,0,0,0,0]],columns=FEATURES)
x=pd.read_csv(Path(__file__).with_name('example.csv'))
assert prepare(x).shape==(1,22)
assert classify(np.array([[.9,.08,.02],[.8,.15,.05],[.86,.01,.13]])).tolist()==[0,1,2]
print('Schema and decision tests passed')

print(score(load(),x))
