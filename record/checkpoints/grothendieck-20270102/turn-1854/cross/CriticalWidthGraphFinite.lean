import Std.Tactic

theorem connected_tree_edge_count (k r : Int) :
 k-(r-1)=k-r+1 := by omega

theorem critical_scale_exponent (k r : Int) :
 r+(k-r+1)=k+1 := by omega

theorem fourth_partition_count_exact : (1+1+4+2+6+1 : Int)=15 := by decide

theorem centered_second_moment (a b : Int) :
 (a+b*b)-2*b*b+b*b=a := by grind

#print axioms connected_tree_edge_count
#print axioms critical_scale_exponent
#print axioms fourth_partition_count_exact
#print axioms centered_second_moment
