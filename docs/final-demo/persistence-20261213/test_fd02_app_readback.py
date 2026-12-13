"""Offline harness checks only; fake application sessions and fake credential."""
import json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import fd02_app_readback as app

class FakeSession:
    aliases={}
    def __init__(self,jar):
        self.jar=jar;self.token=None;self.key=getattr(jar,'filename',None)
    def request(self,path,method='GET',data=None):
        if path=='/api/auth/csrf':return 200,{'data':{'csrfToken':'SYNTHETIC_CSRF'}}
        if path=='/api/auth/login':
            alias=next(k for k,v in app.ACCOUNTS.items() if v[0]==data['email']);self.aliases[self.key]=alias
            assert data['password']=='SYNTHETIC_PASSWORD_'+alias
            return 200,{'data':{'user':{'email':data['email'],'role':app.ACCOUNTS[alias][1]},'csrfToken':'SYNTHETIC_CSRF'}}
        if path=='/api/auth/logout':return 204,None
        alias=self.aliases.get(self.key,'V')
        if path=='/api/auth/me':
            return 200,{'data':{'id':'SYNTHETIC_'+alias,'email':app.ACCOUNTS[alias][0],'role':app.ACCOUNTS[alias][1]}}
        if alias=='V':return 401,{'error':{'code':'AUTH_REQUIRED'}}
        if alias=='P1' and ('/api/organizer/' in path or path.startswith('/api/events/')):return 403,{'error':{'code':'FORBIDDEN'}}
        if alias in ['O2','P2']:return 404,{'error':{'code':'NOT_FOUND'}}
        if path.startswith('/api/registrations/mine'):return 200,{'data':[{'id':app.A},{'id':app.C}],'page':{'nextOffset':None}}
        if path.startswith('/api/registrations/'):
            rid=path.rsplit('/',1)[1];return 200,{'data':{'id':rid,'participantId':'SYNTHETIC_P1','createdAt':'SYNTHETIC_TIME','registeredAt':'SYNTHETIC_TIME','cancelledAt':None if rid==app.A else 'SYNTHETIC_CANCEL','status':'ACTIVE' if rid==app.A else 'CANCELLED','event':{'id':app.E if rid==app.A else app.EC}}}
        eid=app.E if app.E in path else app.EC
        if '/attendance' in path:return 200,{'data':{'eventId':eid,'activeRegistered':1 if eid==app.E else 0,'checkedIn':1 if eid==app.E else 0,'notCheckedIn':0,'attendancePercent':100 if eid==app.E else 0}}
        if '/registrations?' in path:return 200,{'data':[{'id':app.A,'createdAt':'SYNTHETIC_TIME','checkedInAt':'SYNTHETIC_TIME','canCheckIn':False}] if eid==app.E else [],'page':{'nextOffset':None}}
        return 200,{'data':{'id':eid,'capacity':2,'startsAt':'SYNTHETIC_TIME','registrationDeadline':'SYNTHETIC_TIME','registeredCount':1 if eid==app.E else 0,'remainingPlaces':1 if eid==app.E else 2}}

class Harness(unittest.TestCase):
    def test_full_pre_post_without_network(self):
        root=Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory(dir=root,prefix='fd02-app-fake-') as t:
            self.assertTrue(Path(t).resolve().is_relative_to(root))
            credential_json=json.dumps({app.CREDENTIAL_KEYS[a]:'SYNTHETIC_PASSWORD_'+a for a in app.ACCOUNTS})
            with patch.object(app,'Session',FakeSession),patch.object(app.subprocess,'check_output',return_value=credential_json):
                self.assertEqual(app.readback('pre',Path(t)),0)
                self.assertEqual(app.readback('post',Path(t)),0)
            result=json.loads((Path(t)/'auth/post-public.json').read_text())
            self.assertTrue(result['sameSavedSessionsReadAfterRollout'])
            self.assertTrue(result['testSessionsSignedOut'])
            self.assertTrue(all(result['prePostComparison'].values()))
            self.assertNotIn('SYNTHETIC_PASSWORD',(Path(t)/'auth/pre-public.json').read_text())

    def test_business_post_guard_prevents_network(self):
        session=app.Session(app.http.cookiejar.CookieJar())
        with patch.object(session.opener,'open') as network:
            with self.assertRaises(AssertionError):session.request('/api/registrations/'+app.A+'/cancel','POST',{})
            network.assert_not_called()

if __name__=='__main__':unittest.main(verbosity=2)
