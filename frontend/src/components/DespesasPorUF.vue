<template>
  <div class="container">
    <h2>Total Geral de Despesas</h2>
    <p class="total">
      R$ {{ totalGeral }}
    </p>

    <div class="chart">
      <Bar
        :key="chartKey"
        :data="chartData"
        :options="chartOptions"
      />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from "vue";
import { Bar } from "vue-chartjs";
import {
  Chart as ChartJS,
  BarElement,
  CategoryScale,
  LinearScale,
  Tooltip,
  Legend,
} from "chart.js";
import { api } from "../services/api";

ChartJS.register(
  BarElement,
  CategoryScale,
  LinearScale,
  Tooltip,
  Legend
);

const chartKey = ref(0);

const chartData = ref({
  labels: [],
  datasets: [
    {
      label: "Total de Despesas por UF",
      backgroundColor: "#42A5F5",
      data: [],
    },
  ],
});

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
};

const totalGeral = computed(() =>
  chartData.value.datasets[0].data
    .reduce((sum, v) => sum + v, 0)
    .toLocaleString("pt-BR")
);

onMounted(async () => {
  const { data } = await api.get("/estatisticas/por-uf");

  chartData.value = {
    labels: data.map(d => d.uf),
    datasets: [
      {
        label: "Total de Despesas por UF",
        backgroundColor: "#42A5F5",
        data: data.map(d => Number(d.total)),
      },
    ],
  };

  chartKey.value++;
});
</script>

<style scoped>
.container {
  margin-top: 20px;
}

.total {
  font-size: 24px;
  font-weight: bold;
  margin-bottom: 20px;
}

.chart {
  height: 400px;
}
</style>
