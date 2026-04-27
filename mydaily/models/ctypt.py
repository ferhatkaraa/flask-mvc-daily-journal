
locklist = [
    23957519768519897953,
    49982853446564755649,
    22873735278442111153,
    36825277818138787591,
    52923561248373552511,
    16449171913459714493,
    7924435824624771431,
    31456555533898783933,
    51359977933284478621,
    77628317846853534559,
    3521751375328512339436957,
    1157289543112417996111763,
    5653552611345331258113263,
    3349399388522567546828317,
    4844419653999768992397371,
    3952876275633748265594683,
    6832634798477941888969669,
    8179674599253183364371179,
    8677184294864348814718751,
    5529334441422872784413321
]


lockkey = 1
unlockkey = 2




class mytext:
    
    def __init__(self,_file):
        self._file = _file
        self.islocked = None
        
        
    def _lock(self):
        if self.islocked == False:
            self._file = 1#şifreleme methodu
            self.islocked = True 
            return
        raise("LOCKED EROR")
    
    
    def _unlock(self):
        if self.islocked == True:
            self._file = 1#şifre çözme methodu
            self.islocked = False 