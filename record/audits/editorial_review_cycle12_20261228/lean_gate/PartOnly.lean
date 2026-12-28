import Bgs.TraceStatement
open Finset
namespace Bgs.TracePartitionBridge

set_option maxRecDepth 4096 in
set_option maxHeartbeats 2000000 in
/-- Finite partition enumeration, checked without a native oracle. -/
theorem partitions_two :
    TraceStatement.partitionsOf 2 =
      { {{0}, {1}}, {{0, 1}} } := by
  decide +kernel

set_option maxRecDepth 4096 in
set_option maxHeartbeats 2000000 in
/-- All five partitions of three labels, checked by finite enumeration. -/
theorem partitions_three :
    TraceStatement.partitionsOf 3 =
      { {{0}, {1}, {2}}, {{0, 1}, {2}}, {{0, 2}, {1}},
        {{1, 2}, {0}}, {{0, 1, 2}} } := by
  decide +kernel


#print axioms partitions_two
#print axioms partitions_three
end Bgs.TracePartitionBridge
