"""Prepare local four-column records from the Caravan 7540792 ZIP."""
import argparse
import os
from pathlib import Path
from zipfile import ZipFile
import pandas as pd

DATA=Path(__file__).resolve().parents[1]/'data'
COLUMNS=['date','streamflow','total_precipitation_sum','potential_evaporation_sum']

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive',type=Path)
    parser.add_argument('--out',type=Path,default=Path(os.getenv('HYDRO_INPUTS','inputs')))
    args=parser.parse_args()
    selected=pd.read_csv(DATA/'HYSETS_SELECTION_FRAME.csv')
    ids=set(selected.loc[selected.selected,'gauge_id'])
    with ZipFile(args.archive) as archive:
        names=archive.namelist()
        for region in ['camels','hysets','camelsbr','camelscl','camelsgb','lamah','camelsaus']:
            attrs=args.out/'caravan_attributes'/region
            flow=args.out/'caravan_csv_4col'/region
            for folder in (attrs,flow):
                folder.mkdir(parents=True,exist_ok=True)
            for family in ['other','caravan','hydroatlas']:
                name=f'attributes_{family}_{region}.csv'
                (attrs/name).write_bytes(archive.read(f'Caravan/attributes/{region}/{name}'))
            prefix=f'Caravan/timeseries/csv/{region}/'
            chosen=[n for n in names if n.startswith(prefix+region+'_') and n.endswith('.csv')
                    and (region!='hysets' or Path(n).stem in ids)]
            if not chosen or (region=='hysets' and len(chosen)!=636):
                raise ValueError('Unexpected archive membership: '+region)
            for name in chosen:
                with archive.open(name) as src:
                    frame=pd.read_csv(src,usecols=COLUMNS,float_precision='round_trip')
                frame[COLUMNS].to_csv(flow/(Path(name).name+'.gz'),index=False,compression='gzip')
            print(region,len(chosen))

if __name__=='__main__':
    main()

