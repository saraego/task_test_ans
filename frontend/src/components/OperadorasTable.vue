<template>
  <div>
    <!-- Campo de busca -->
    <input
      v-model="search"
      placeholder="Buscar por Registro ANS ou Razão Social"
      class="search"
    />

    <!-- Loading e erros -->
    <p v-if="loading">Carregando...</p>
    <p v-if="error" class="error">{{ error }}</p>
    <p v-if="!loading && operadoras.length === 0">Nenhum resultado encontrado</p>

    <!-- Tabela -->
    <table v-if="!loading && operadoras.length">
      <thead>
        <tr>
          <th>Registro ANS</th>
          <th>Razão Social</th>
          <th>UF</th>
        </tr>
      </thead>
      <tbody>
        <tr
          v-for="op in filteredOperadoras"
          :key="op.reg_ans"
          @click="goToDetails(op.reg_ans)"
          class="row"
        >
          <td>{{ op.reg_ans }}</td>
          <td>{{ op.razao_social }}</td>
          <td>{{ op.uf }}</td>
        </tr>
      </tbody>
    </table>

    <!-- Paginação -->
    <div v-if="totalPages > 1" class="pagination">
      <button @click="prevPage" :disabled="currentPage === 1">Anterior</button>
      <span>Página {{ currentPage }} de {{ totalPages }}</span>
      <button @click="nextPage" :disabled="currentPage === totalPages">
        Próxima
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from "vue";
import { useRouter } from "vue-router";
import { api } from "../services/api";

const router = useRouter();

// Estados
const operadoras = ref([]);
const loading = ref(false);
const error = ref(null);

const search = ref("");
const currentPage = ref(1);
const itemsPerPage = 10;
const totalPages = ref(1);

// Função para buscar dados da API
async function fetchOperadoras() {
  try {
    loading.value = true;
    const response = await api.get("/operadoras", {
      params: { page: currentPage.value, limit: itemsPerPage },
    });

    operadoras.value = response.data.data;
    totalPages.value = Math.ceil(response.data.total / itemsPerPage);
  } catch (err) {
    console.error(err);
    error.value = "Erro ao carregar operadoras";
  } finally {
    loading.value = false;
  }
}

// Busca inicial
onMounted(fetchOperadoras);

// Recarregar quando a página mudar
watch(currentPage, fetchOperadoras);

// Computed para busca filtrada
const filteredOperadoras = computed(() =>
  operadoras.value.filter((op) =>
    `${op.reg_ans}${op.razao_social}`
      .toLowerCase()
      .includes(search.value.toLowerCase())
  )
);

// Navegação de página
function prevPage() {
  if (currentPage.value > 1) currentPage.value--;
}

function nextPage() {
  if (currentPage.value < totalPages.value) currentPage.value++;
}

// Redirecionar para detalhes
function goToDetails(regAns) {
  router.push(`/operadoras/${regAns}`);
}
</script>

<style scoped>
.search {
  margin-bottom: 10px;
  padding: 6px;
  width: 100%;
}

.row {
  cursor: pointer;
}

.row:hover {
  background-color: #f2f2f2;
}

.pagination {
  margin-top: 10px;
  display: flex;
  gap: 10px;
  align-items: center;
}

.error {
  color: red;
}
</style>
