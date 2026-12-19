import pandas as pd, numpy as np, json
from scipy import stats
df=pd.read_csv('cleaned_sales_dataset.csv',parse_dates=['Order_Date'])
cn=df.groupby('Customer_ID').Order_ID.transform('count');df['rep']=cn>1
out={}
a=df[df.rep].Total_Sales;b=df[~df.rep].Total_Sales
t,p=stats.ttest_ind(a,b,equal_var=False)
d=a.mean()-b.mean();se=np.sqrt(a.var()/len(a)+b.var()/len(b));dfw=se**4/((a.var()/len(a))**2/(len(a)-1)+(b.var()/len(b))**2/(len(b)-1));ci=(d-stats.t.ppf(.975,dfw)*se,d+stats.t.ppf(.975,dfw)*se)
sp=np.sqrt(((len(a)-1)*a.var()+(len(b)-1)*b.var())/(len(a)+len(b)-2))
out['t1']=dict(n_rep=len(a),n_one=len(b),m_rep=a.mean(),m_one=b.mean(),diff=d,t=t,p=p,ci=ci,d=d/sp,mw_p=stats.mannwhitneyu(a,b).pvalue)
g=pd.crosstab(df.Gender,df.Category);c,p,dof,_=stats.chi2_contingency(g);out['t2']=dict(chi2=c,p=p,dof=dof,cramers=np.sqrt(c/(g.values.sum()*(min(g.shape)-1))))
groups=[x.Total_Sales.values for _,x in df.groupby('Category')];F,p=stats.f_oneway(*groups);out['t3']=dict(F=F,p=p,kw_p=stats.kruskal(*groups).pvalue)
cu=df.groupby('Customer_ID').agg(o=('Order_ID','count'),city=('City','last'),g=('Gender','first')).reset_index();cu['rep']=cu.o>1
cu=cu[cu.city!='Unknown'];ct=pd.crosstab(cu.city,cu.rep);c,p,dof,_=stats.chi2_contingency(ct);out['t4']=dict(chi2=c,p=p,dof=dof,n=len(cu),min_exp=float(stats.contingency.expected_freq(ct).min()))
# two-prop: Pune+Delhi+Mumbai vs Kolkata+Gaya+Hyderabad? simple: top3 vs bottom
hi=cu[cu.city.isin(['Pune','Delhi','Mumbai'])].rep;lo=cu[~cu.city.isin(['Pune','Delhi','Mumbai'])].rep
x1,n1,x2,n2=hi.sum(),len(hi),lo.sum(),len(lo);pp=(x1+x2)/(n1+n2);z=(x1/n1-x2/n2)/np.sqrt(pp*(1-pp)*(1/n1+1/n2));out['t4b']=dict(p1=x1/n1,p2=x2/n2,z=z,p=2*(1-stats.norm.cdf(abs(z))))
# gender AOV
m=df[df.Gender=='Male'].Total_Sales;f=df[df.Gender=='Female'].Total_Sales;t,p=stats.ttest_ind(m,f,equal_var=False);out['t5']=dict(m=m.mean(),f=f.mean(),t=t,p=p)
print(json.dumps(out,indent=1,default=float))
