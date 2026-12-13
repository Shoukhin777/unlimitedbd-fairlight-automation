# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import MagicMock,patch
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_gain(self):
        self.assertEqual(run(E)["tracks"][0]["estimated_peak_dbfs"],-6)
    def test_safe(self):
        self.assertFalse(run(E)["review_required"])
    def test_clipping(self):
        d=copy.deepcopy(E);d["tracks"][0]["gain_db"]=12;self.assertTrue(run(d)["review_required"])
    def test_duplicate(self):
        self.assertRaises(ValueError,run,dict(E,tracks=E["tracks"]*2))
    def test_bad_peak(self):
        d=copy.deepcopy(E);d["tracks"][0]["peak_dbfs"]=2;self.assertRaises(ValueError,run,d)
    def test_actual_api_contract(self):
        from core import inspect
        a=MagicMock();t=a.GetProjectManager.return_value.GetCurrentProject.return_value.GetCurrentTimeline.return_value;t.GetTrackCount.return_value=2;t.GetItemListInTrack.side_effect=[[1],[1,2]];self.assertEqual(inspect(a)["tracks"][1]["item_count"],2);t.GetTrackCount.assert_called_once_with("audio")
