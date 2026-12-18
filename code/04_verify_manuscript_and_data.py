"""Rebuild summaries, refit OLS models, and check both release documents."""
import argparse, hashlib, json, re, runpy
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import spearmanr, t
from docx import Document

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / 'data'
M = ROOT / 'manuscript'
def csv(pattern):
    return pd.read_csv(next(D.glob(pattern)))
def require(ok, label):
    if not ok:
        raise ValueError(label)
def close(a,b,tol=1e-7):
    np.testing.assert_allclose(a,b,atol=tol,rtol=1e-7,equal_nan=True)
def digest(s):
    return hashlib.sha256(s.encode('utf8')).hexdigest()

def spatial(b):
    z=b.flat_u50_GMS_a030
    block=[np.floor(b.gauge_lat/2),np.floor(b.gauge_lon/2)]
    rows=[]
    for name,w in [('Gauge',np.ones(len(b))),('Continent',1/z.groupby(b.continent).transform('size')),
                   ('2° block',1/z.groupby(block).transform('size')),('Area',b.area)]:
        order=np.argsort(z)
        cum=np.cumsum(np.asarray(w)[order])
        med=z.median() if name=='Gauge' else z.iloc[order[np.searchsorted(cum,cum[-1]/2)]]
        rows.append([name, f'{100*med:.2f}',f'{100*np.average(z>=.30,weights=w):.2f}'])
    return rows

def thresholds(ph):
    rows=[]
    for reg in ['flat_u50','seas_irr_u50']:
        p=ph[(ph.scope=='GLOBAL')&(ph.regime==reg)]
        for cut in [10,20,25,30,35]:
            e=p.E_temp_median>=cut/100
            g=p.GMS_median>=cut/100
            rows.append([reg,str(cut),*map(str,[e.sum(),g.sum(),(e&~g).sum(),(e|g).sum()])])
            if cut==30 and reg=='seas_irr_u50':
                require((len(p),e.sum(),g.sum(),(e&~g&p.alpha.eq(0)).sum())==(30,30,20,5),'irrigation')
    return rows

def caravan(b,ph):
    require(b.gauge_id.nunique()==len(b)==2478 and b.n_complete_years.sum()==72985,'basin sample')
    close([b['flat_u50_'+k].median()*100 for k in ['F_annual','F_monthly','F_daily_0','drought_blindness','GMS_a030']],[100,86.4,81.3,90.5,18.3],.051)
    require([r[2] for r in spatial(b)][:3]==['25.46','33.88','46.38'],'weights')
    engine=runpy.run_path(str(ROOT/'code/01_run_global_caravan_benchmark.py'))
    def compare(new,old,keys,n):
        require(len(new)==len(old)==n and not old.duplicated(keys).any(),'grid keys')
        def sort(f):
            return f.sort_values(keys).reset_index(drop=True).replace('',np.nan)
        pd.testing.assert_frame_equal(sort(new),sort(old),check_dtype=False,check_categorical=False,atol=1e-8,rtol=1e-6)
    compare(engine['phase_table'](b),ph,['scope','regime','aridity_bin','alpha'],750)
    thresholds(ph)
    reg=csv('CARAVAN_FOREST*')
    compare(engine['regression_table'](b),reg,['spec','scope','regime','outcome','alpha','term'],1980)
    for (_,_,_,_,_),r in reg.groupby(['spec','scope','regime','outcome','alpha'],dropna=False):
        for mode,df in [('cluster',r.N_clusters-1),('HC3',r.N-len(r))]:
            ok=~r.singleton_dependent_term if mode=='HC3' else r.N.gt(0)
            est=r.loc[ok,'estimate_pp']
            se=r.loc[ok,mode+'_SE']
            margin=se*t.ppf(.975,df[ok])
            close(r.loc[ok,mode+'_CI95_low'],est-margin)
            close(r.loc[ok,mode+'_CI95_high'],est+margin)
            close(r.loc[ok,mode+'_p'],2*t.sf(abs(est/se),df[ok]))
    print('PASS 2,478 gauges, 750 phase rows, 1,980 regression rows with cluster and HC3 inference')

def dams(ph):
    x=csv('RESOPSUS_OBS*').sort_values('DAM_ID')
    a=csv('RESOPSUS_ANNUAL*')
    require(len(a)==7246 and a.outflow.eq(0).sum()==60 and not a.duplicated(['DAM_ID','year']).any(),'dam-year records')
    a['covered']=np.minimum(a.inflow,a.outflow)
    a['ratio']=a.covered/a.outflow.where(a.outflow>0)
    a['flag']=(a.inflow>=.98*a.outflow)&(a.short>=30)
    annual=a.groupby('DAM_ID')
    g=annual.sum()
    close(g.index,x.DAM_ID)
    close(g.excess/g.outflow,x.GMS_obs)
    close(g.outflow/g.inflow,x.utilization_obs)
    close(annual.ratio.mean(),x.F_annual_obs)
    close(g.flag,x.blind_years_30)
    close((g.covered/g.outflow).median(),.986112349)
    close(g.covered.sum()/g.outflow.sum(),.953982969)
    require((x.E_temp_obs<=x.GMS_obs+1e-12).all(),'timing inequality')
    for sub,expected in [(x,[205,183,33.73,19.59,.7824,.1513]),
                         (x[x.utilization_obs.between(.8,1.2)],[177,156,32.55,18.53,.9422,.9290]),
                         (x[x.DAM_ID.ne(1916)],[204,182,33.69,18.65,.8096,.1623])]:
        z=sub.dropna(subset=['GMS_stor_drawdown'])
        y=z.GMS_stor_drawdown
        close([len(sub),len(z),100*sub.GMS_obs.median(),100*sub.total_release_excess_MCM.sum()/sub.total_outflow_MCM.sum()],expected[:4],.0051)
        close([spearmanr(z.GMS_obs,y).statistic,z.GMS_obs.corr(y)],expected[4:],.00006)
        close(z.storage_drawdown_MCM/z.storage_transition_outflow_MCM,y)
        if len(z)==183:
            require((z.inflow_source.str.strip()==z.storage_source.str.strip()).sum()==151 and (y>1).sum()==13,'agency matches')
            close([100*z.GMS_obs_storage_matched.median(),100*y.median()],[30.69,32.34],.0051)
            close(spearmanr(z.GMS_obs_storage_matched,y).statistic,.782826,.00001)
        if len(z)==156:
            close([z.GMS_obs_storage_matched.corr(y),spearmanr(z.GMS_obs_storage_matched,y).statistic],[.9214,.9382],.00006)
    dams=x[x.within_75_km].dropna(subset=['alpha_obs_active','aridity_bin','alpha_bin'])
    require(len(dams)==181 and dams.utilization_obs.between(.4,.6).sum()==6,'climate match')
    close([dams.utilization_obs.median(),spearmanr(dams.alpha_obs_active,dams.GMS_obs).statistic],[.968,.562],.00051)
    p=ph[(ph.scope=='GLOBAL')&(ph.regime=='flat_u50')]
    def predict(r):
        edges=[0,.15,.30,.60]
        rows=p[(p.aridity_bin==r.aridity_bin)&(np.digitize(p.alpha,edges)==np.digitize(r.alpha_obs_active,edges))].sort_values('alpha')
        return rows.loc[(rows.alpha-r.alpha_obs_active).abs().idxmin(),'zone']
    obs=np.select([dams.GMS_obs<.1,dams.GMS_obs<.3],['I','II'],'III')
    require((obs==dams.zone).all(),'observed zone')
    matrix=pd.crosstab(dams.apply(predict,axis=1),obs)
    close(matrix.values,[[18,51,63],[2,19,28]])
    require(csv('RESOPSUS_PHASE*')['cf_u0.50_zone_agreement_count'].sum()==67,'earlier phase')
    grs=csv('GRS_GLOBAL*')
    strict=grs.noninterpolated_median_annual_swing_km3.notna()
    close([grs.median_annual_swing_km3.count(),strict.sum(),grs.median_annual_swing_km3.sum(),grs.noninterpolated_median_annual_swing_km3.sum(),grs.loc[strict,'median_annual_swing_km3'].sum()],[7115,1635,1096.2,526.4,510.4],.05)
    print('PASS full, exclusion, closure and common-date cohorts, annual weighting, zone agreement and GRS')

def hangzhou():
    u=csv('spatial_units.csv')
    for scope,vals in zip(['S01_PRIMARY','SIX_DOMAIN_UNION'],[[59.21,57.94],[17.92,15.39]]):
        t=u[u.scope==scope]
        a=t[t.IS_OUT_OF_ZHEJIANG_PROVINCE.astype(str)=='True']
        close([100*a[k].sum()/t[k].sum() for k in ['base_total_share','flow_weighted_share']],vals,.0051)
    f=csv('Table_423_4*')
    p=f[(f.case=='PRIMARY60')&f.electricity_multiplier.eq(1)&f.PAC_multiplier.eq(1)]
    p=p[p.E.between(.25,.75)&p.P.between(.25,.75)]
    require(len(p)==27 and (f.delta_IC_CNY_year==0).sum()==10,'cost grid')
    close(p.B_CNY_switched_m3-p.delta_IC_CNY_year/p.switched_m3,p.B_star_CNY_switched_m3)
    vals=p[p.B_CNY_switched_m3.eq(0)&p.E.eq(p.P)].sort_values('E')
    stars=-vals.delta_IC_CNY_year/vals.switched_m3
    info=csv('Table_423_5*').iloc[0]
    close(stars,[info.B_star_low_exposures,info.B_star_mid,info.B_star_high_exposures])
    close(stars,[-.0285,-.0571,-.0856],.000051)
    span=p.delta_IC_CNY_year.max()-p.delta_IC_CNY_year.min()
    close(100*.1*p.switched_m3.iloc[0]/span,info.share_pct)
    close([p.delta_IC_CNY_year.min()/1e6,p.delta_IC_CNY_year.max()/1e6],[-4.13,26.11],.005)
    v=csv('utility_valuation.csv').set_index('metric')
    close(v.loc['headline_va',['low','high']].to_numpy(float)/vals.delta_IC_CNY_year.iloc[1],[42.9,58.0],.05)
    h=json.loads((D/'MULTISCALE_BENCHMARK_SUMMARY.json').read_text('utf8'))['hangzhou']['temporal_full']
    close([h['annual_delivered_m3']/h['green_m3'],h['Fu_volume_m3']/h['green_m3']],[1.010,11.102],.0006)
    w=csv('Table_423_2*').dropna(subset=['monthly_detection_pct'])
    close([w.monthly_detection_pct.max(),w.breach_95_days.min(),w.breach_95_days.max()],[0,12,120])
    print('PASS composite and flow-only shares, switching, timing, signed savings and breakeven spreads')


def parse(text):
    """Preserve table structure, signs, inequalities, values, and paragraph order."""
    require(bool(text.strip()),'empty manuscript or SI')
    tables=[]
    prose=[]
    for block in text.strip().split('\n\n'):
        if block.startswith('|'):
            rows=[[v.strip() for v in row.strip('|').split('|')] for row in block.splitlines()]
            require(len(rows)>2 and all(len(row)==len(rows[0]) for row in rows),'malformed table')
            tables.append([rows[0]]+rows[2:])
        else:
            nums=re.findall(r'[<>≤≥+−-]?\d[\d,]*(?:\.\d+)?[%×]?',block)
            if nums:
                prose.append(nums)
    return tables,prose

def documents(main,si,word=False):
    require('## Results' in main and '## Discussion' in main,'missing Results')
    require(si.strip().startswith('# Supplementary Information'),'missing SI')
    require(all('**Table '+str(i)+'.' in main for i in range(1,4)),'main tables')
    require(all('**Supplementary Table S'+str(i)+'.' in si for i in range(1,7)),'SI tables')
    require('33.7%' in main.partition('## Results')[2].partition('## Discussion')[0],'release excess')
    expected=json.loads((D/'reported_values.json').read_text('utf8'))
    for key,text in [('01',main),('02',si)]:
        tables,prose=parse(text)
        ref=expected[key]
        require(len(tables)==len(ref['tables']),key+' table count')
        for i,rows in enumerate(tables):
            require(digest(json.dumps(rows,ensure_ascii=False))==ref['tables'][i],f'{key} table block {i+1} changed')
        require(prose==ref['numbers'],key+' prose or equation numbers changed')
        require(digest(text.strip())==ref['text'],key+' content changed')
        if word:
            doc=Document(next(M.glob(key+'*.docx')))
            require(len(doc.tables)==len(tables),'Word table count')
            for i,table in enumerate(doc.tables):
                actual=[[c.text for c in row.cells] for row in table.rows]
                require(actual==tables[i],f'Word table {i+1} differs')
            pars=[p.text for p in doc.paragraphs if p.text]
            expected_pars=[re.sub(r'<sup>|</sup>|\x60','',p.strip('*') if p.startswith('**') else p.lstrip('# ')) for p in text.strip().split('\n\n') if not p.startswith(('|','> '))]
            require(pars==expected_pars,'Word paragraphs differ from Markdown '+key)
    require(tables[-1][-1][2]=='63.66','cost span')
    return True

def bind_tables(article,si,b,ph):
    """Compare displayed table values directly with denominators and rounded estimates."""
    mt,_=parse(article)
    st,_=parse(si)
    def val(s):
        return float(s.replace('−','-').replace(',',''))
    for region,n,years,*est in mt[0][1:6]:
        z=b if region=='Global' else b[b.continent==region]
        close([val(n),val(years)],[len(z),z.n_complete_years.sum()])
        close(list(map(val,est)),[z['flat_u50_'+k].median()*100 for k in ['F_annual','F_monthly','F_daily_0','drought_blindness']],.05001)
    regimes=['flat_u25','flat_u50','flat_u70','seas_urb_u50','seas_irr_u50']
    for reg,row in zip(regimes,mt[1][1:6]):
        close(list(map(val,row[3:6])),[b[reg+'_'+k].median()*100 for k in ['F_daily_0','E_temp','GMS_a030']],.05001)
        z=ph[(ph.scope=='GLOBAL')&(ph.regime==reg)]
        require(row[-1]=='/'.join(str(z.zone.eq(q).sum()) for q in ['I','II','III']),'Table 2 zones')
    reg=csv('CARAVAN_FOREST*')
    reg=reg[(reg.regime=='flat_u50')&(reg.outcome=='GMS')&(reg.alpha==.3)]
    for scope,predictor,n,blocks,est,ci in mt[2][1:]:
        spec='B' if scope=='Global' else 'C_B' if scope in b.continent.unique() else 'D'
        name=scope.replace('Global','GLOBAL').replace('–','-').replace('≥','>=')
        term={'Soil water':'swc_pc_syr','Snow fraction':'frac_snow','Forest cover':'for_pc_sse'}[predictor]
        row=reg[(reg.spec==spec)&(reg.scope==name)&(reg.term==term)].iloc[0]
        close(list(map(val,[n,blocks,est,*ci.split(' to ')])),[row.N,row.N_clusters,row.estimate_pp,row.cluster_CI95_low,row.cluster_CI95_high],.00501)
    require(st[1][1:]==spatial(b),'Table S1b')
    models=['Y_fu_mm_yr','Y_zhang_w1_mm_yr','Y_invest317_Z10_mm_yr','Y_invest317_dynZ_mm_yr','Y_zhang_w2_mm_yr']
    for i,(region,model,r,r2,pred,rmse) in enumerate(st[2][1:]):
        z=b if region=='Global' else b[b.continent==region]
        y=z.Q_bar_yr
        x=z[models[i%5]]
        corr=x.corr(y)
        close(list(map(val,[r,r2,pred])),[corr,corr*corr,1-((x-y)**2).sum()/((y-y.mean())**2).sum()],.000501)
        close(val(rmse),np.sqrt(((x-y)**2).mean()),.05001)
    for rows,regime in zip(st[3:8],regimes):
        for label,n,*entries in rows[1:]:
            band=label.replace('–','-').replace('≥','>=')
            z=ph[(ph.scope=='GLOBAL')&(ph.regime==regime)&(ph.aridity_bin==band)].sort_values('alpha')
            require(len(entries)==len(z)==6,'S3 capacity grid')
            for entry,r in zip(entries,z.itertuples()):
                g,e,zone=entry.split(' / ')
                close([val(n),val(g),val(e)],[r.N,r.GMS_median*100,r.E_temp_median*100],.05001)
                require(zone==r.zone,'S3 class')
    require(sum(len(rows)-1 for rows in st if rows[0][0]=='Term')*3==1980,'S5 coefficient count')
    print('PASS direct links to coverage, annual models, phase cells and coefficients')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--main',type=Path,default=M/'01_NatureWater_Main_Manuscript.md')
    parser.add_argument('--si',type=Path,default=M/'02_Supplementary_Information.md')
    parser.add_argument('--self-test-mutations',action='store_true')
    args=parser.parse_args()
    article=args.main.read_text('utf-8-sig')
    si=args.si.read_text('utf-8-sig')
    documents(article,si,True)
    if args.self_test_mutations:
        for a,s,case in [(article.replace('33.7%','99.9%'),si,'33.7% to 99.9%'),
                         (article.replace('| 86.4 |','| 99.9 |',1),si,'Table 1 86.4 to 99.9'),
                         (article,'','empty SI'),(article,si.replace('59.21','99.99'),'S6 share'),
                         (article,si.replace('33.73','99.99'),'S4b release excess'),
                         (article.replace('−2.16 |','−9.99 |'),si,'Table 3 coefficient')]:
            try:
                documents(a,s)
            except ValueError as e:
                print('PASS rejected',case,'-',e)
            else:
                raise RuntimeError('mutation escaped: '+case)
    ph=csv('CARAVAN_GLOBAL_PHASE*')
    basins=pd.read_parquet(D/'CARAVAN_GLOBAL_BASIN_METRICS.parquet')
    bind_tables(article,si,basins,ph)
    caravan(basins,ph)
    dams(ph)
    hangzhou()
    for name,value in json.loads((D/'COMPARATOR_SHA256.json').read_text()).items():
        require(hashlib.sha256((D/name).read_bytes()).hexdigest()==value,'comparator '+name)
    print('PASS Main and SI including every table cell, Word paragraphs and numerical claims')

if __name__=='__main__':
    main()

