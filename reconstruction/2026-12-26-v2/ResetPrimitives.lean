import Std
namespace Family159ResetBridge

theorem tail_excess_le_support (a r b : Int)
    (ha : b ≤ a) (hr : b ≤ r) :
    2*b-r ≤ a := by omega

theorem period_mass_half (M a t r b : Int)
    (ha : 0≤a) (hden : 3*a≤M) (ht : 1≤t)
    (hb1 : b≤a) (hb2 : b≤r) :
    2*(t*a+b) ≤ t*M+r := by
  have hneg : 2*a-M≤ -a := by omega
  have h1 := Int.mul_le_mul_of_nonneg_left hneg (show 0≤t by omega)
  have h2 := Int.mul_le_mul_of_nonneg_right ht ha
  have h3 : 2*b-r≤a := tail_excess_le_support a r b hb1 hb2
  grind

theorem square_reset_no_constant_fraction (M C len : Nat)
    (hM : 0<M) (hlen : len≤M) (hfrac : M*M≤C*len) :
    M≤C := by
  exact Nat.le_of_mul_le_mul_right (Nat.le_trans hfrac (Nat.mul_le_mul_left C hlen)) hM

theorem reset_product_three_halves (M a t : Int)
    (ha : 0≤a) (hden : 3*a≤M) (ht : 1≤t) :
    2*t*a+a ≤ t*M := by
  have hneg : 2*a-M≤ -a := by omega
  have h1 := Int.mul_le_mul_of_nonneg_left hneg (show 0≤t by omega)
  have h2 := Int.mul_le_mul_of_nonneg_right ht ha
  grind

#print axioms tail_excess_le_support
#print axioms period_mass_half
#print axioms square_reset_no_constant_fraction
#print axioms reset_product_three_halves
end Family159ResetBridge
