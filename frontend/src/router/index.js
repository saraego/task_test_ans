import { createRouter, createWebHistory } from "vue-router";
import OperadorasTable from "../components/OperadorasTable.vue";
import OperadoraDetalhe from "../components/OperadoraDetalhe.vue";

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: "/", component: OperadorasTable },
    { path: "/operadoras/:cnpj", component: OperadoraDetalhe },
  ],
});

export default router;
