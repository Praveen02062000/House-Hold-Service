import { defineStore } from "pinia";
import axios from "axios";



const BACKENDURL = "http://localhost:5000";



export const MAIN_HHM_STORE = defineStore('hhmstore', {
    state: () => {
        return {
            AppAsset: { load: true, err: false, data: {} },
            userId: "",
            LoginStatus: { status: true, details: null, err: { status: false, message: null } },
            Orders: [],
            locations: []
        }
    },
    actions: {
        GETASSETSDATA: async function () {
            try {


                const resback = await (await axios.get(BACKENDURL + "/servicedata/householdservice11062000/all")).data
                if (resback !== "Invalid api-key") {
                    this.AppAsset = { load: false, err: false, data: resback }
                    return "valid"
                } else {
                    this.AppAsset = { load: false, err: true, data: {} }
                    return "invalid"
                }


            }
            catch (err) {
                this.AppAsset = { load: false, err: true, data: {} }
                return "err"
            }
        },
        GETLOCATIONSDATA: async function () {

            const locdata = await (await axios.get(BACKENDURL + "/locations")).data;
            this.locations = locdata;


        },
        SETLOGINSTATUS: function (data) {
            if (data) {
                this.LoginStatus = data
            }
        },
        GETSERVICEDETAILSTATUS: async function (tokendetails) {
            try {
                if (tokendetails) {
                    let tokens = tokendetails.split(";");

                    if (tokens.length > 1) {
                        let filtertoken = tokens.filter((val) => {
                            return val.split("=")[0].trim() === "HHMSERVICELOGINTOKEN";
                        })

                        if (filtertoken.length > 0) {
                            let currenttoken = filtertoken[0].trim();
                            let tokenAnduser = currenttoken.split('userID');
                            let backurl = BACKENDURL + `/servicepro/status/${tokenAnduser[0].split("=")[1]}/${tokenAnduser[1]}`;
                            const resback = await (await axios.get(backurl)).data;
                            if (resback.status === "invalid") {
                                this.userId = ""
                                return "invalid"
                            } else {
                                this.userId = tokenAnduser[1]
                                return "valid"
                            }
                        }


                    } else {
                        let tokenAnduser = tokendetails.split('userID');
                        let backurl = BACKENDURL + `/servicepro/status/${tokenAnduser[0].split("=")[1]}/${tokenAnduser[1]}`;
                        const resback = await (await axios.get(backurl)).data;
                        if (resback.status === "invalid") {
                            // this.LoginStatus = { status: true, details: null, err: { status: false, message: null } };
                            // NavigateRouter.push("/service/login")
                            this.userId = ""
                            return 'invalid'
                        } else {
                            this.userId = tokenAnduser[1]
                            return "valid"
                        }
                    }

                } else {
                    return "invalid"
                }
            }
            catch (err) {
                console.log(err.message);
                return "err"
            }

        },
        GETUSERDETAILS: async function (mail) {
            try {
                const userdata = await (await axios.get(BACKENDURL + `/servicepro/userdetails/${mail}`)).data;
                console.log(userdata)
                this.LoginStatus.details = userdata.userdata
                this.Orders = userdata.orderdata
                return "done"
            }
            catch (err) {
                console.log(err)
            }
        },
        GETORDERDATA: async function (mail) {
            try {
                const orderdata = await (await axios.get(BACKENDURL + `/${mail}`)).data
                console.log(orderdata)
            }
            catch (err) {
                console.log(err)
            }
        }
    },
    getters: {
        getCategoryData: (state) => {
            let categoryData = JSON.parse(JSON.stringify(state.AppAsset.data)).category
            return categoryData
        },
        getAllServiceItem: (state) => {
            let servicedata = JSON.parse(JSON.stringify(state.AppAsset.data)).servicedata
            return servicedata
        },
        getLocation: (state) => {
            let locations = JSON.parse(JSON.stringify(state.locations))
            return locations
        }

    }

})


