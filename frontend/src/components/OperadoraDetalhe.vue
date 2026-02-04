<template>
  <div>
    <p v-if="loading">Carregando...</p>
    <p v-if="error">{{ error }}</p>

    <div v-if="operadora">
      <h2>{{ operadora.razao_social }}</h2>
      <p><strong>CNPJ:</strong> {{ operadora.cnpj }}</p>
      <p><strong>UF:</strong> {{ operadora.uf }}</p>

      <h3>Histórico de Despesas</h3>
      <ul>
        <li v-for="d in despesas" :key="d.trimestre">
          {{ d.trimestre }} - R$ {{ d.valor.toLocaleString("pt-BR") }}
        </li>
      </ul>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { useRoute } from "vue-router";
import { api } from "../services/api";

const route = useRoute();
const cnpj = route.params.cnpj;

const operadora = ref(null);
const despesas = ref([]);
const loading = ref(false);
const error = ref(null);

onMounted(async () => {
  try {
    loading.value = true;

    const opRes = await api.get(`/operadoras/${cnpj}`);
    const despRes = await api.get(`/operadoras/${cnpj}/despesas`);

    operadora.value = opRes.data;
    despesas.value = despRes.data;
  } catch {
    error.value = "Erro ao carregar dados da operadora";
  } finally {
    loading.value = false;
  }
});
</script>
