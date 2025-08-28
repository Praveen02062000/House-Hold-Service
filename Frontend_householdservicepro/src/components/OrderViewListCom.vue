<template>
    <div class="alert alert-dark ovlc-con">
        <div class="top-ovlc">
            <h6>Client name : {{ props.cusname }}</h6>
            <h6>Client Mobile : {{ props.mobile }}</h6>
        </div>
        <div class="add-det">
            <p>
                <Strong>Client Address</Strong> : {{ props.add }}
            </p>
            <p><strong>Landmark :</strong> {{ props.land }} <strong>Requested date</strong> : {{ props.date }}</p>
        </div>
        <div class="action-btn" v-if="props.viewpoint === 'req'">
            <button class="btn btn-success" @click="Acceptvalue(props.orderid)">Accept Order</button>
            <button class="btn btn-danger">cancel</button>
        </div>
        <div class="action-btn" v-else-if="props.viewpoint === 'ass'">
            <button class="btn btn-primary" @click="CompletedOrder(props.orderid)">Completed</button>
        </div>

        <div class="action-btn" v-else-if="props.viewpoint === 'completed'">
            <p><strong>Review's :</strong></p>
            <p class="or">{{ props.review }}</p>
            <p><strong>Rating : {{ props.rating }}</strong></p>
            <div class="reply-con">
                <div class="form-floating">
                    <textarea v-model="replyvalue" class="form-control" placeholder="Leave a comment here"
                        id="floatingTextarea2" style="height: 100px"></textarea>
                    <label for="floatingTextarea2">Review Reply </label>
                </div>
                <button class="btn btn-warning"
                    @click="ReplySubmit(props.orderid, { reply: replyvalue })">Submit</button>
            </div>
        </div>
    </div>
</template>

<script setup>
import { defineProps, defineEmits, ref } from 'vue';

const props = defineProps(["servicename", "cusname", "add", "rating", "reply", "mobile", "land", "date", "types", "orderid", "viewpoint", "review"])
const emits = defineEmits(["accepted", "completed", "replysubmit"]);
const replyvalue = ref(props.reply === null ? "" : props.reply);

function Acceptvalue(value) {
    emits("accepted", value)
}

function CompletedOrder(value) {
    emits("completed", value)
}


function ReplySubmit(orderid, data) {
    emits("replysubmit", orderid, data)
}
</script>
<style scoped>
.or {
    font-size: 13px;
    color: gray;
}

.ovlc-con {
    width: 80%;
    margin: 5px auto;
}

.add-det p {
    font-size: 14px;
    color: rgb(54, 54, 54);
}

.top-ovlc {
    display: flex;
    align-items: start;
    flex-direction: row;
    justify-content: space-between;
}

.top-ovlc h6 {
    font-size: 15px;
}

.action-btn button {
    width: 150px;
    margin-right: 5px;
    margin: 5px;
}
</style>