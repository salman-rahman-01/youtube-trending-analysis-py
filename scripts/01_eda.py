import os, glob, pandas as pd
DATA_DIR = os.path.join('..','data')
OUT = os.path.join('..','data','youtube_merged.csv')

def load_all(data_dir=DATA_DIR):
    files = glob.glob(os.path.join(data_dir,'*.csv'))
    if not files:
        raise FileNotFoundError('Place YouTube CSV files into data/ folder.')
    dfs = [pd.read_csv(f) for f in files]
    df = pd.concat(dfs, ignore_index=True)
    return df

if __name__ == '__main__':
    df = load_all()
    print('Loaded rows:', len(df))
    # basic cleanup
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df = df.drop_duplicates(subset=['video_id','trending_date'])
    df.to_csv(OUT, index=False)
    print('Saved merged file to', OUT)
