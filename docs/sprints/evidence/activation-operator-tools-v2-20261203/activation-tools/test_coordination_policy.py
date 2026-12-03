"""Portable R1/R2 atomic-claim and phase/attempt-journal tests; no operator imports."""
import concurrent.futures,pathlib,tempfile,unittest
from coordination import StageClaims,IngressJournals
from restore_policy import SERVICE,UID
class PhaseAndClaimPolicy(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=pathlib.Path(self.tmp.name)
        self.claims=StageClaims(self.root,'synthetic-window');self.j=IngressJournals(self.root,'synthetic-window',SERVICE,UID)
        self.prefix=SERVICE.split('/services/')[0]+'/operations/'
    def tearDown(self):self.tmp.cleanup()
    def test_only_one_atomic_stage_claim_wins(self):
        def attempt(_):
            try:return self.claims.acquire('execute')
            except ValueError:return None
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:tokens=list(pool.map(attempt,range(24)))
        winners=[t for t in tokens if t];self.assertEqual(len(winners),1);self.claims.finish(winners[0],'execute')
    def test_unknown_claim_is_never_stolen(self):
        token=self.claims.acquire('execute');self.claims.finish(token,'execute',retain_unknown=True)
        with self.assertRaises(ValueError):self.claims.acquire('restore')
    def test_entry_and_restoration_are_distinct_attempts_and_operations(self):
        a=self.j.begin('entry');self.j.receipt('entry',a,self.prefix+'entry');self.j.settle('entry',a,succeeded=True)
        b=self.j.begin('restoration');self.assertNotEqual(a,b)
        with self.assertRaises(ValueError):self.j.receipt('restoration',b,self.prefix+'entry')
    def test_wrong_attempt_receipt_rejected(self):
        self.j.begin('restoration')
        with self.assertRaises(ValueError):self.j.receipt('restoration','x'*32,self.prefix+'restore')
    def test_entry_receipt_cannot_satisfy_unknown_restoration(self):
        a=self.j.begin('entry');self.j.receipt('entry',a,self.prefix+'entry');self.j.settle('entry',a,succeeded=True)
        self.j.begin('restoration')
        with self.assertRaises(ValueError):self.j.require_receipt('restoration')
    def test_cross_phase_file_copy_is_rejected(self):
        a=self.j.begin('entry');self.j.receipt('entry',a,self.prefix+'entry');self.j.settle('entry',a,succeeded=True)
        self.j.path('restoration').write_bytes(self.j.path('entry').read_bytes())
        with self.assertRaises(ValueError):self.j.require_receipt('restoration')
    def test_other_window_receipt_is_rejected(self):
        a=self.j.begin('entry');self.j.receipt('entry',a,self.prefix+'entry')
        other=IngressJournals(self.root,'other-window',SERVICE,UID)
        with self.assertRaises(ValueError):other.require_receipt('entry')
if __name__=='__main__':unittest.main()
