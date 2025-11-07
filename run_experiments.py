"""Runner script that uses algorithms in algorithms/ to perform measurements and save CSVs and plots."""
import os, random, time
from algorithms import bubble, insertion, selection, merge, quick, shell
import pandas as pd, matplotlib.pyplot as plt
random.seed(42)
OUT = os.path.dirname(__file__)
algos = {
    'bubble': bubble.bubble_sort,
    'insertion': insertion.insertion_sort,
    'selection': selection.selection_sort,
    'merge': merge.merge_sort,
    'quick': quick.quick_sort,
    'shell': shell.shell_sort
}
sizes = [10, 100, 1000, 10000]
input_types = ['sorted', 'random', 'reversed']
TRIALS = 3
time_rows=[]; ops_rows=[]; rec_rows=[]
for input_type in input_types:
    for n in sizes:
        if input_type == 'sorted':
            base = list(range(n))
        elif input_type == 'reversed':
            base = list(range(n,0,-1))
        else:
            base = list(range(n)); random.shuffle(base)
        for name, fn in algos.items():
            if n == 10000 and name in ('bubble','insertion','selection'):
                time_rows.append({'algorithm':name,'input_type':input_type,'n':n,'time_mean_s':float('nan')})
                ops_rows.append({'algorithm':name,'input_type':input_type,'n':n,'comparisons':float('nan'),'swaps':float('nan')})
                rec_rows.append({'algorithm':name,'input_type':input_type,'n':n,'recursions':float('nan')})
                continue
            times=[]; comps_list=[]; swaps_list=[]; recs_list=[]
            for t in range(TRIALS):
                arr = base[:]
                start = time.perf_counter()
                sorted_arr, comps, swaps, recursions = fn(arr)
                end = time.perf_counter()
                times.append(end-start)
                comps_list.append(comps); swaps_list.append(swaps); recs_list.append(recursions)
                if t==0 and sorted_arr != sorted(arr):
                    print('WARNING: {} failed to sort n={} type={}'.format(name,n,input_type))
            time_rows.append({'algorithm':name,'input_type':input_type,'n':n,'time_mean_s':sum(times)/len(times)})
            ops_rows.append({'algorithm':name,'input_type':input_type,'n':n,'comparisons':sum(comps_list)/len(comps_list),'swaps':sum(swaps_list)/len(swaps_list)})
            rec_rows.append({'algorithm':name,'input_type':input_type,'n':n,'recursions':sum(recs_list)/len(recs_list)})
df_time = pd.DataFrame(time_rows); df_ops = pd.DataFrame(ops_rows); df_rec = pd.DataFrame(rec_rows)
df_time.to_csv(os.path.join(OUT,'time_table.csv'), index=False)
df_ops.to_csv(os.path.join(OUT,'ops_table.csv'), index=False)
df_rec.to_csv(os.path.join(OUT,'rec_table.csv'), index=False)
for input_type in input_types:
    plt.figure(figsize=(8,5))
    subset = df_time[df_time['input_type']==input_type]
    for name in algos.keys():
        s = subset[subset['algorithm']==name].sort_values('n')
        plt.plot(s['n'], s['time_mean_s'], marker='o', label=name)
    plt.xscale('log'); plt.yscale('log')
    plt.xlabel('n (log scale)'); plt.ylabel('time (s, log scale)')
    plt.title(f'Tempo de execução por algoritmo - {input_type}'); plt.legend(); plt.grid(True, which='both', ls='--', linewidth=0.5); plt.tight_layout()
    plt.savefig(os.path.join(OUT,f'time_plot_{input_type}.png')); plt.close()
print('Done. Results in', OUT)
