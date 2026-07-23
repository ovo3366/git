<template>
  <view class="charts-box">
    <qiun-data-charts type="line" :chartData="chartData" :opts="opts" />
  </view>
</template>
<script>
import qiunDataCharts from '../../components/qiun-data-charts/components/qiun-data-charts/qiun-data-charts.vue';
export default {
  components: { qiunDataCharts },
  props: { id: String, vm: Object, title: String },
  computed: {
    chartData(){
      const xAxis = (this.vm && this.vm.xAxis) || [];
      const names = (this.vm && this.vm.names) || [];
      const values = (this.vm && this.vm.values) || [];
      return { categories: xAxis, series: names.map((n,i)=>({ name:n, data: values.map(r=>r[i]||0) })) };
    },
    opts(){
      return {
        color: ["#1890FF","#91CB74","#FAC858","#EE6666","#73C0DE","#3CA272","#FC8452","#9A60B4","#ea7ccc"],
        padding: [15,10,0,15],
        enableScroll: false,
        legend: {},
        xAxis: {
          disableGrid: true
        },
        yAxis: {
          gridType: "dash",
          dashLength: 2
        },
        extra: {
          line: {
            type: "curve",
            width: 2,
            activeType: "hollow"
          }
        }
      }
    }
  }
}
</script>

