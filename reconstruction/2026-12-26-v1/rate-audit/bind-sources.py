import subprocess,hashlib,json,re,argparse
from pathlib import Path
ap=argparse.ArgumentParser(description='Bind exact rate-engine source anchors');ap.add_argument('--upstream',required=True,type=Path);ap.add_argument('--output',required=True,type=Path);a=ap.parse_args();R=a.upstream.resolve();O=a.output.resolve();O.mkdir(parents=True,exist_ok=False)
PIN='3344da59991ed94f9ba711217b29c1d760badfa6'
PRIOR='adc7f1241b42e322a6451854ab7e4b4c146bf78a'
L='lean/OAI/Combinatorics/Progressions/'
M='preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/sections/'
files={
 "lean/docs/159.md":["## Scope"],
 "lean/ComparatorChallenges/ErdosReciprocal.lean":["theorem manuscriptReciprocalProgressionTheorem","  sorry"],
 L+'Model.lean':['def QuantitativeDensityBound'],
 L+'Results/Conclusions.lean':['theorem exists_manuscriptRelativePatchPower','theorem manuscript_main_theorems','theorem manuscriptQuantitativeDensityTheorem'],
 L+'Estimates/UniformRelativePatchSource.lean':['theorem eventually_exp_loglog_rpow_le','theorem subquadratic_patch_descent','def SubquadraticPatchSource','theorem quantitative_density_of_patch_source','theorem APFreeInterval.patch_of_relative_absolute','theorem subquadratic_patch_source_of_relative_family','theorem exists_subquadratic_patch_source_of_uniform_relative_lifting','theorem quantitative_density_bound_of_uniform_relative_lifting','theorem manuscript_targets_of_uniform_relative_lifting'],
 L+'Probability/DensityBoundFromInvariant.lean':['theorem quantitativeDensityBound_of_eventually','theorem quantitative_density_of_no_invariant'],
 L+'Estimates/AmplificationFinalCostGrowth.lean':['def amplificationGain','theorem amplificationGain_closed','def amplificationResource','theorem log_amplificationResource_le','def levelCoefficient','def gainExponent','def potentialExponent','theorem gain_base_at_selected_level'],
 L+'Dynamics/AmplificationSourceResourceBudget.lean':['theorem amplificationResource_log_at_selected_level','def amplificationSourceLogCoefficient','theorem amplificationSource_final_cost_spec'],
 L+'Linear/AmplificationSourceRankBudget.lean':['theorem log_linear_amplification_rank_source'],
 L+'Dynamics/RelativePatchAmplificationIteration.lean':['theorem LowDensityRelativeAbsoluteRule.iterate','theorem lowDensityRelativeAbsoluteRule_eventually_selected'],
 L+'Probability/RelativeSourceDensityParameter.lean':['def densityParameter','theorem selected_amplification_log_gain','theorem density_parameter_ge_of_invariant_failure','theorem density_le_exp_sub_parameter','theorem no_interval_invariant_of_descent'],
 L+'Linear/SubquadraticRankPayment.lean':['theorem subquadratic_rank_exponents','theorem density_invariant_with_general_loss'],
 L+'Dynamics/PatchIterationBudget.lean':['theorem patch_reset_cutoff_of_loglog','theorem subquadratic_patch_iteration_budgets'],
 L+'Dynamics/ResourceControlledPatchReset.lean':['theorem resource_controlled_patch_reset'],
 L+'Sampling/ScoredPatchDensityStep.lean':['theorem scored_patch_density_step'],
 L+'Polynomial/SlicedPolynomialPatchReset.lean':['theorem logarithmic_polynomial_patch_reset','theorem sliced_polynomial_patch_reset'],
 L+'Polynomial/PolynomialProductReset.lean':['theorem quantitative_polynomial_patch_reset'],
 L+'Estimates/RelativePatchAmplification.lean':['def RelativePatchAbsoluteRule','def RelativePatchInductionRule','def RelativePatchPowerInductionRule'],
 L+'Estimates/RelativePatchScalarBaseFin.lean':['theorem exists_relativePatch_scalarBase_fin_power'],
 L+'Estimates/PreparedRelativePositivePassage.lean':['theorem exists_preparedRelativePatchPowerPassage'],
 L+'Estimates/CanonicalEmptyLayerGeometry.lean':['def scalarNativeDimension'],
 M+'00-introduction.tex':['label{ap:main}','label{ap:threshold}'],
 M+'01-setup.tex':['label{ap:increment}'],
 M+'08-iteration.tex':['label{ap:iteration:dimensions}','label{ap:iteration:widths}','label{ap:iteration:closure}'],
 M+'09-consequences.tex':['label{ap:weighted:dyadic}','label{ap:weighted:logarithmic}'],
}
def git(*args):return subprocess.check_output(['git','-C',str(R),*args])
out=[]
for path,anchors in files.items():
 raw=git('show',f'{PIN}:{path}');blob=git('rev-parse',f'{PIN}:{path}').decode().strip()
 try:old=git('rev-parse',f'{PRIOR}:{path}').decode().strip()
 except subprocess.CalledProcessError:old=None
 calc=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
 if calc!=blob:raise ValueError(path)
 lines=raw.decode('utf8').splitlines()
 refs={}
 for x in anchors:
  matches=[i+1 for i,l in enumerate(lines)if x in l]
  if not matches:raise ValueError((path,x))
  refs[x]=matches[0]
 out.append({'path':path,'gitBlob':blob,'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw),'priorBlob':old,'sameAsPrior':old==blob,'anchors':refs})
data={'repositoryCommit':PIN,'priorAuditCommit':PRIOR,'sources':out,'count':len(out),'exactBlobCheck':'SHA1 git object independently recomputed from committed bytes; no working files'}
(O/'source-receipt.json').write_text(json.dumps(data,indent=2)+'\n','utf8')
print(len(out),'sources; changed',sum(not x['sameAsPrior']for x in out));print([x['path']for x in out if not x['sameAsPrior']])
