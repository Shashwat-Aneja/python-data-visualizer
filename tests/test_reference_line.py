import json
import data_visualizer as app

def test_reference_line_and_summary(tmp_path,monkeypatch):
    source=tmp_path/'a.csv';summary=tmp_path/'s.json';source.write_text('value\n1\n2\n')
    lines=[];monkeypatch.setattr(app.plt,'axhline',lambda value,**kwargs:lines.append(value))
    assert app.visualize_data(source,output_dir=tmp_path/'charts',reference_y=1.5,summary_output=summary)==0
    assert lines==[1.5,1.5] and json.loads(summary.read_text())['reference_y']==1.5

def test_reference_validation_precedes_input():
    assert app.visualize_data('missing',reference_y=float('inf'))==1
    assert app.visualize_data('missing',reference_y=0,log_y=True)==1
