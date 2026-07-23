<template>
  <view class="charts-box">
    <qiun-data-charts type="rose" :chartData="chartData" :opts="opts" />
  </view>
</template>
<script>
import qiunDataCharts from '../../components/qiun-data-charts/components/qiun-data-charts/qiun-data-charts.vue';
export default {
  components: { qiunDataCharts },
  props: { id: String, list: Array, title: String },
  computed: {
    chartData(){
      const list = this.list || [];
      return { series: [{ name: this.title || '玫瑰图', data: list.map(i=>({ name: i.name, value: i.value })) }] };
    },
    opts(){ return { legend: { show: true } } }
  }
}
</script>

